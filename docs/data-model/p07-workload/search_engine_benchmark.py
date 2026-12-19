#!/usr/bin/env python3
"""Disposable, synthetic-only PostgreSQL FTS vs OpenSearch benchmark.

The corpus is derived deterministically from the approved P-07 profile. Search text is
synthetic and exists only to exercise the two engines with identical documents.
No HLA production schema, data, IAM adapter, or deployment is touched.
"""
from __future__ import annotations
import concurrent.futures, json, os, statistics, time, threading, urllib.request, urllib.error, subprocess, re
from http.client import HTTPConnection
from urllib.parse import urlsplit
from pathlib import Path

import psycopg

PG_DSN = os.environ["PG_DSN"]
OS_URL = os.environ.get("OS_URL", "http://localhost:9200").rstrip("/")
INDEX = "hla-p07-benchmark"
_OS_PARSED = urlsplit(OS_URL)
_OS_HOST = _OS_PARSED.hostname or "localhost"
_OS_PORT = _OS_PARSED.port or (443 if _OS_PARSED.scheme == "https" else 80)
_os_http_local = threading.local()
BATCH = 1000
VOCAB = {
    "en": ["knowledge", "science", "learning", "evidence", "research", "history", "system", "content"],
    "ru": ["знание", "наука", "обучение", "свидетельство", "исследование", "история", "система", "контент"],
    "de": ["wissen", "wissenschaft", "lernen", "beleg", "forschung", "geschichte", "system", "inhalt"],
}
QUERIES = [("en", "knowledge"), ("en", "science"), ("ru", "знание"), ("ru", "наука"),
           ("de", "wissen"), ("de", "forschung")]

def http(method, path, body=None, content_type="application/json"):
    data = None if body is None else (body if isinstance(body, bytes) else json.dumps(body).encode())
    req = urllib.request.Request(OS_URL + path, data=data, method=method,
                                 headers={"Content-Type": content_type})
    with urllib.request.urlopen(req, timeout=60) as res:
        raw = res.read()
        return json.loads(raw) if raw else {}

def make_docs():
    # Fixed-size workload, deliberately smaller than the full corpus initially.
    # The approved full corpus is generated and retained separately as its own evidence.
    for i in range(100_000):
        locale = ("en", "ru", "de")[i % 3]
        words = VOCAB[locale]
        # Every document gets two deterministic known terms and neutral filler.
        a, b = words[(i // 3) % len(words)], words[(i // 7 + 2) % len(words)]
        yield {
            "id": f"doc-{i:06d}", "locale": locale,
            # Keep locale, publication state and visibility statistically independent.
            "publication_state": ("Published", "Draft", "Retracted")[(i // 3) % 3],
            "visibility": ("Public", "Private", "Restricted")[(i // 7) % 3],
            "is_current": i % 5 != 0,
            "body": f"{a} {b} {a} synthetic document {i:06d}",
        }

def setup_pg(conn):
    with conn.cursor() as cur:
        cur.execute("DROP TABLE IF EXISTS p07_search_bench")
        cur.execute("""CREATE UNLOGGED TABLE p07_search_bench(
            id text PRIMARY KEY, locale text NOT NULL, publication_state text NOT NULL,
            visibility text NOT NULL, is_current boolean NOT NULL, body text NOT NULL,
            search_vector tsvector GENERATED ALWAYS AS
              (to_tsvector('simple', coalesce(body,''))) STORED)""")
        cur.execute("CREATE INDEX p07_search_bench_fts ON p07_search_bench USING GIN(search_vector)")
    conn.commit()

def load_pg(conn, docs):
    with conn.cursor() as cur:
        cur.executemany("""INSERT INTO p07_search_bench
          (id,locale,publication_state,visibility,is_current,body)
          VALUES (%(id)s,%(locale)s,%(publication_state)s,%(visibility)s,%(is_current)s,%(body)s)""", docs)
    conn.commit()

def setup_os():
    try: http("DELETE", "/" + INDEX)
    except urllib.error.HTTPError as e:
        if e.code != 404: raise
    http("PUT", "/" + INDEX, {"settings":{"number_of_shards":1,"number_of_replicas":0},
         "mappings":{"properties":{"id":{"type":"keyword"},"locale":{"type":"keyword"},
         "publication_state":{"type":"keyword"},"visibility":{"type":"keyword"},
         "is_current":{"type":"boolean"},"body":{"type":"text"}}}})
    deadline=time.time()+120
    while time.time()<deadline:
        try:
            if http("GET","/_cluster/health").get("status") in ("yellow","green"): return
        except Exception: pass
        time.sleep(2)
    raise RuntimeError("OpenSearch did not become healthy")

def load_os(docs):
    for start in range(0,len(docs),BATCH):
        chunk=docs[start:start+BATCH]
        lines=[]
        for d in chunk:
            lines.append(json.dumps({"index":{"_index":INDEX,"_id":d["id"]}}))
            lines.append(json.dumps(d))
        response = http("POST","/_bulk?refresh=false",("\n".join(lines)+"\n").encode(),"application/x-ndjson")
        if response.get("errors"):
            failures = [item for item in response.get("items", []) if any(v.get("error") for v in item.values())]
            raise RuntimeError(f"OpenSearch bulk indexing reported {len(failures)} failed items: {failures[:3]}")
    http("POST",f"/{INDEX}/_refresh",{})

def pg_search(conn, locale, term):
    with conn.cursor() as cur:
        cur.execute("""SELECT id FROM p07_search_bench
          WHERE search_vector @@ plainto_tsquery('simple', %s)
            AND locale=%s AND publication_state='Published'
            AND visibility='Public' AND is_current=true LIMIT 20""",(term,locale))
        return [r[0] for r in cur.fetchall()]

def os_search(locale, term):
    q={"size":20,"query":{"bool":{"must":[{"match":{"body":term}}],
       "filter":[{"term":{"locale":locale}},{"term":{"publication_state":"Published"}},
                 {"term":{"visibility":"Public"}},{"term":{"is_current":True}}]}}}
    for attempt in range(2):
        conn=getattr(_os_http_local,"conn",None)
        if conn is None:
            conn=HTTPConnection(_OS_HOST,_OS_PORT,timeout=60)
            _os_http_local.conn=conn
        try:
            conn.request("POST",f"/{INDEX}/_search",body=json.dumps(q),
                         headers={"Content-Type":"application/json"})
            response=conn.getresponse()
            raw=response.read()
            if response.status>=400:
                raise RuntimeError(f"OpenSearch HTTP {response.status}: {raw[:400]!r}")
            return [x["_id"] for x in json.loads(raw)["hits"]["hits"]]
        except OSError:
            try: conn.close()
            except Exception: pass
            _os_http_local.conn=None
            if attempt==1: raise

def summarize(values):
    values=sorted(values)
    if not values: return {"requests":0,"errors":0}
    def pct(p): return round(values[min(len(values)-1, int((len(values)-1)*p))],3)
    return {"requests":len(values),"p50_ms":pct(.50),"p95_ms":pct(.95),"p99_ms":pct(.99),
            "mean_ms":round(statistics.mean(values),3),"min_ms":round(values[0],3),
            "max_ms":round(values[-1],3)}

def docker_service_ids():
    raw=subprocess.run(["docker","ps","--format","{{.ID}} {{.Image}}"],check=True,
                       capture_output=True,text=True).stdout
    found={}
    for line in raw.splitlines():
        parts=line.split(maxsplit=1)
        if len(parts)!=2: continue
        cid,image=parts
        if image.startswith("postgres:17"): found["postgresql"]=cid
        if image.startswith("opensearchproject/opensearch:2.19.1"): found["opensearch"]=cid
    if set(found)!={"postgresql","opensearch"}:
        raise RuntimeError(f"Could not identify both benchmark service containers: {found}")
    return found

def restart_services():
    ids=docker_service_ids()
    subprocess.run(["docker","restart",ids["postgresql"],ids["opensearch"]],
                   check=True,capture_output=True,text=True,timeout=180)
    deadline=time.time()+240
    while time.time()<deadline:
        states={}
        for name,cid in ids.items():
            raw=subprocess.run(["docker","inspect","--format",
                "{{if .State.Health}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}",cid],
                check=True,capture_output=True,text=True).stdout.strip()
            states[name]=raw
        if all(v=="healthy" for v in states.values()): return
        time.sleep(3)
    raise RuntimeError(f"Benchmark containers did not become healthy after restart: {states}")

def resource_sampler():
    stop=threading.Event()
    samples=[]
    def sample():
        while not stop.wait(1):
            try:
                raw=subprocess.run(["docker","stats","--no-stream","--format",
                    "{{.Name}}|{{.CPUPerc}}|{{.MemUsage}}|{{.MemPerc}}"],
                    capture_output=True,text=True,timeout=15,check=True).stdout
                for line in raw.splitlines():
                    parts=line.split("|")
                    if len(parts)==4:
                        samples.append({"container":parts[0],"cpu_percent":parts[1],
                                        "memory_usage":parts[2],"memory_percent":parts[3]})
            except Exception as exc:
                samples.append({"sampling_error":str(exc)[:240]})
    thread=threading.Thread(target=sample,daemon=True)
    thread.start()
    return stop,thread,samples

def resource_summary(samples):
    by_container={}
    for item in samples:
        if "container" not in item: continue
        row=by_container.setdefault(item["container"],{"samples":0,"cpu_percent_max":0.0,
                                                        "memory_percent_max":0.0,"memory_bytes_max":0,
                                                        "memory_usage_max":""})
        row["samples"]+=1
        try: row["cpu_percent_max"]=max(row["cpu_percent_max"],float(item["cpu_percent"].rstrip("%")))
        except Exception: pass
        try: row["memory_percent_max"]=max(row["memory_percent_max"],float(item["memory_percent"].rstrip("%")))
        except Exception: pass
        token=item["memory_usage"].split("/")[0].strip()
        match=re.match(r"^([0-9.]+)(B|KiB|MiB|GiB|TiB)$",token)
        if match:
            factor={"B":1,"KiB":1024,"MiB":1024**2,"GiB":1024**3,"TiB":1024**4}[match.group(2)]
            size=int(float(match.group(1))*factor)
            if size>row["memory_bytes_max"]:
                row["memory_bytes_max"]=size
                row["memory_usage_max"]=token
    return {"sampling_interval_seconds":1,"containers":by_container,
            "sampling_errors":[x["sampling_error"] for x in samples if "sampling_error" in x]}

def measure_batch(fn,n):
    values=[]
    for i in range(n):
        locale,term=QUERIES[i%len(QUERIES)]
        t=time.perf_counter(); fn(locale,term); values.append((time.perf_counter()-t)*1000)
    return values

def run_concurrent(engine,workers,requests_per_worker):
    latencies=[]
    errors=[]
    lock=threading.Lock()
    barrier=threading.Barrier(workers)
    total=workers*requests_per_worker
    started=time.perf_counter()
    def worker(worker_id):
        conn=None
        try:
            barrier.wait(timeout=180)
            if engine=="postgresql": conn=psycopg.connect(PG_DSN,connect_timeout=90)
            for j in range(requests_per_worker):
                locale,term=QUERIES[(worker_id*requests_per_worker+j)%len(QUERIES)]
                t=time.perf_counter()
                try:
                    if engine=="postgresql": pg_search(conn,locale,term)
                    else: os_search(locale,term)
                    elapsed=(time.perf_counter()-t)*1000
                    with lock: latencies.append(elapsed)
                except Exception as exc:
                    with lock: errors.append(str(exc)[:240])
        except Exception as exc:
            with lock: errors.extend([str(exc)[:240]]*requests_per_worker)
        finally:
            if conn is not None: conn.close()
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(worker,range(workers)))
    elapsed=time.perf_counter()-started
    stats=summarize(latencies)
    stats.update({"workers":workers,"requests_target":total,"successes":len(latencies),
                  "errors":len(errors),"elapsed_seconds":round(elapsed,3),
                  "throughput_requests_per_second":round(len(latencies)/elapsed,2) if elapsed else 0,
                  "error_samples":errors[:10]})
    return stats

def pg_diagnostics(conn):
    with conn.cursor() as cur:
        cur.execute("SELECT pg_relation_size('p07_search_bench'), pg_relation_size('p07_search_bench_fts')")
        table_bytes,index_bytes=cur.fetchone()
        cur.execute("""EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)
          SELECT id FROM p07_search_bench
          WHERE search_vector @@ plainto_tsquery('simple', %s)
            AND locale=%s AND publication_state='Published'
            AND visibility='Public' AND is_current=true LIMIT 20""",QUERIES[0][::-1])
        plan=cur.fetchone()[0]
    return {"table_bytes":table_bytes,"gin_index_bytes":index_bytes,"explain_analyze":plan}

def os_diagnostics():
    stats=http("GET",f"/{INDEX}/_stats/store,docs,search,indexing")
    prim=stats["indices"][INDEX]["primaries"]
    total=stats["indices"][INDEX]["total"]
    nodes=http("GET","/_nodes/stats/os,process,jvm,fs,thread_pool")
    node_summary={}
    for nid,node in nodes.get("nodes",{}).items():
        node_summary[nid]={"cpu_percent":node.get("process",{}).get("cpu",{}).get("percent"),
          "heap_used_bytes":node.get("jvm",{}).get("mem",{}).get("heap_used_in_bytes"),
          "heap_max_bytes":node.get("jvm",{}).get("mem",{}).get("heap_max_in_bytes"),
          "search_thread_pool":node.get("thread_pool",{}).get("search",{})}
    return {"document_count":prim.get("docs",{}).get("count"),
      "store_bytes":prim.get("store",{}).get("size_in_bytes"),
      "search_query_total":total.get("search",{}).get("query_total"),
      "search_query_time_ms":total.get("search",{}).get("query_time_in_millis"),
      "index_total":total.get("indexing",{}).get("index_total"),"nodes":node_summary}

def main():
    docs=list(make_docs())
    conn=psycopg.connect(PG_DSN)
    # The official postgres image does not accept max_connections as an initdb flag.
    # Persist it with ALTER SYSTEM, then restart the disposable service before tests.
    conn.autocommit=True
    with conn.cursor() as cur:
        cur.execute("ALTER SYSTEM SET max_connections = '600'")
    conn.close()
    restart_services()
    conn=psycopg.connect(PG_DSN,connect_timeout=90)
    setup_pg(conn); setup_os()
    load_pg(conn,docs); load_os(docs)
    with conn.cursor() as cur:
        cur.execute("SELECT count(*) FROM p07_search_bench")
        pg_count=cur.fetchone()[0]
    os_count=http("GET",f"/{INDEX}/_count")["count"]
    assert pg_count==len(docs),f"PostgreSQL loaded {pg_count}, expected {len(docs)}"
    assert os_count==len(docs),f"OpenSearch loaded {os_count}, expected {len(docs)}"
    query_counts=[]
    for locale,term in QUERIES:
        pg_ids=pg_search(conn,locale,term); os_ids=os_search(locale,term)
        assert pg_ids and os_ids,f"No eligible hits for {locale}/{term}"
        query_counts.append({"locale":locale,"term":term,
                             "postgresql_hits":len(pg_ids),"opensearch_hits":len(os_ids)})
        with conn.cursor() as cur:
            cur.execute("""SELECT count(*) FROM p07_search_bench WHERE id=ANY(%s)
              AND NOT(locale=%s AND publication_state='Published'
              AND visibility='Public' AND is_current=true)""",(pg_ids,locale))
            assert cur.fetchone()[0]==0,"PostgreSQL ACL filter leak"
        bad=http("POST",f"/{INDEX}/_search",{"size":0,"query":{"bool":{
          "must":[{"ids":{"values":os_ids}}],"must_not":[{"bool":{"filter":[
          {"term":{"locale":locale}},{"term":{"publication_state":"Published"}},
          {"term":{"visibility":"Public"}},{"term":{"is_current":True}}]}}]}}})
        assert bad["hits"]["total"]["value"]==0,"OpenSearch ACL filter leak"

    stop,sampler,samples=resource_sampler()
    cold={"postgresql":[],"opensearch":[]}
    warm={"postgresql":[],"opensearch":[]}
    try:
        # Each cold repeat restarts both disposable service containers, clearing
        # process caches while retaining the already indexed synthetic corpus.
        for repeat in range(5):
            restart_services()
            try: conn.close()
            except Exception: pass
            stale_http=getattr(_os_http_local,"conn",None)
            if stale_http is not None:
                try: stale_http.close()
                except Exception: pass
                _os_http_local.conn=None
            conn=psycopg.connect(PG_DSN,connect_timeout=90)
            for locale,term in QUERIES:
                t=time.perf_counter(); pg_search(conn,locale,term)
                cold["postgresql"].append((time.perf_counter()-t)*1000)
                t=time.perf_counter(); os_search(locale,term)
                cold["opensearch"].append((time.perf_counter()-t)*1000)
            warm["postgresql"].extend(measure_batch(lambda l,t:pg_search(conn,l,t),100))
            warm["opensearch"].extend(measure_batch(os_search,100))
        concurrency={
          "sustained_100": {
            "postgresql":run_concurrent("postgresql",100,10),
            "opensearch":run_concurrent("opensearch",100,10)},
          "burst_500": {
            "postgresql":run_concurrent("postgresql",500,1),
            "opensearch":run_concurrent("opensearch",500,1)}
        }
    finally:
        stop.set(); sampler.join(timeout=5)
    with conn.cursor() as cur:
        cur.execute("SELECT count(*) FROM p07_search_bench")
        assert cur.fetchone()[0]==len(docs),"PostgreSQL document count changed during test"
    assert http("GET",f"/{INDEX}/_count")["count"]==len(docs),"OpenSearch document count changed during test"
    pg_diag=pg_diagnostics(conn)
    os_diag=os_diagnostics()
    resource=resource_summary(samples)
    errors=sum(concurrency[profile][engine]["errors"]
               for profile in concurrency for engine in concurrency[profile])
    result={
      "run":"P07-SEARCH-ENGINE-BENCHMARK-005","status":"PASS" if errors==0 else "PARTIAL",
      "profile":{"documents":len(docs),"postgresql_indexed_documents":pg_count,
        "opensearch_indexed_documents":os_count,"synthetic_only":True,
        "locales":["en","ru","de"],"cold_repeats":5,"warm_repeats":5,
        "warm_requests_per_engine":500,"sustained_concurrency":100,
        "sustained_requests_per_engine":1000,"burst_concurrency":500,
        "burst_requests_per_engine":500},
      "correctness":{"acl_leakage":"0 observed for returned results",
        "all_locale_queries_nonempty":True,"query_hit_counts":query_counts,
        "document_counts_stable":True,"result_set_parity":"not asserted"},
      "latency":{"cold_service_restart_first_query":{
          "postgresql_fts":summarize(cold["postgresql"]),
          "opensearch":summarize(cold["opensearch"])},
        "warm_5_repeats":{
          "postgresql_fts":summarize(warm["postgresql"]),
          "opensearch":summarize(warm["opensearch"])}},
      "concurrency":concurrency,
      "diagnostics":{"postgresql":pg_diag,"opensearch":os_diag},
      "resource_observations":resource,
      "limitations":[
        "Cold repeats restart disposable engine containers; host page cache is not explicitly purged.",
        "The synthetic corpus is 100k search documents, not the full entities/relations/revisions/actors dataset.",
        "PostgreSQL simple text configuration is a baseline; Russian morphology and relevance are not evaluated.",
        "No production ACL adapter, HLA schema, write/revocation propagation or numeric SLO is tested.",
        "Results are environment-specific and do not select an engine."
      ]}
    Path("artifacts").mkdir(exist_ok=True)
    Path("artifacts/p07-search-benchmark-result.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
    conn.close()

if __name__=="__main__": main()
if __name__=="__main__": main()
