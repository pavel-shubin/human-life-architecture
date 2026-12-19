#!/usr/bin/env python3
"""Disposable, synthetic-only PostgreSQL FTS vs OpenSearch benchmark.

The corpus is derived deterministically from the approved P-07 profile. Search text is
synthetic and exists only to exercise the two engines with identical documents.
No HLA production schema, data, IAM adapter, or deployment is touched.
"""
from __future__ import annotations
import concurrent.futures, json, os, statistics, time, threading, urllib.request, urllib.error
from pathlib import Path

import psycopg

PG_DSN = os.environ["PG_DSN"]
OS_URL = os.environ.get("OS_URL", "http://localhost:9200").rstrip("/")
INDEX = "hla-p07-benchmark"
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
    return [x["_id"] for x in http("POST",f"/{INDEX}/_search",q)["hits"]["hits"]]

def timed(fn, n):
    values=[]
    for i in range(n):
        t=time.perf_counter(); fn(*QUERIES[i%len(QUERIES)]); values.append((time.perf_counter()-t)*1000)
    values.sort()
    def pct(p): return round(values[min(len(values)-1, int((len(values)-1)*p))],3)
    return {"requests":n,"p50_ms":pct(.50),"p95_ms":pct(.95),"p99_ms":pct(.99),
            "mean_ms":round(statistics.mean(values),3)}

def main():
    docs=list(make_docs())
    conn=psycopg.connect(PG_DSN)
    setup_pg(conn); setup_os()
    load_pg(conn,docs); load_os(docs)
    with conn.cursor() as cur:
        cur.execute("SELECT count(*) FROM p07_search_bench")
        pg_count = cur.fetchone()[0]
    os_count = http("GET", f"/{INDEX}/_count")["count"]
    assert pg_count == len(docs), f"PostgreSQL loaded {pg_count}, expected {len(docs)}"
    assert os_count == len(docs), f"OpenSearch loaded {os_count}, expected {len(docs)}"
    # ACL invariant plus non-empty per-locale query coverage.
    query_counts = []
    for locale,term in QUERIES:
        pg_ids=pg_search(conn,locale,term); os_ids=os_search(locale,term)
        assert pg_ids, f"PostgreSQL returned no eligible hits for {locale}/{term}"
        assert os_ids, f"OpenSearch returned no eligible hits for {locale}/{term}"
        query_counts.append({"locale": locale, "term": term,
                             "postgresql_hits": len(pg_ids), "opensearch_hits": len(os_ids)})
        with conn.cursor() as cur:
            if pg_ids:
                cur.execute("SELECT count(*) FROM p07_search_bench WHERE id=ANY(%s) AND NOT(locale=%s AND publication_state='Published' AND visibility='Public' AND is_current=true)",(pg_ids,locale))
                assert cur.fetchone()[0]==0, "PostgreSQL ACL filter leak"
        bad=http("POST",f"/{INDEX}/_search",{"size":0,"query":{"bool":{"must":[{"ids":{"values":os_ids}}],"must_not":[{"bool":{"filter":[{"term":{"locale":locale}},{"term":{"publication_state":"Published"}},{"term":{"visibility":"Public"}},{"term":{"is_current":True}}]}}]}}})
        # Exact parity is intentionally not asserted: analyzer/ranking semantics differ.
        assert bad["hits"]["total"]["value"]==0, "OpenSearch ACL filter leak"
    pg_warm=timed(lambda l,t: pg_search(conn,l,t),100)
    os_warm=timed(os_search,100)
    # A bounded concurrent smoke, not the approved 100/500 target profile.
    def run_concurrent(engine, workers, requests):
        t=time.perf_counter()
        local = threading.local()
        def call(i):
            locale, term = QUERIES[i % len(QUERIES)]
            if engine == "postgresql":
                if not hasattr(local, "conn"):
                    local.conn = psycopg.connect(PG_DSN)
                return pg_search(local.conn, locale, term)
            return os_search(locale, term)
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
            list(pool.map(call,range(requests)))
        return round(time.perf_counter()-t,3)
    result={"run":"P07-SEARCH-ENGINE-BENCHMARK-001","status":"PASS",
      "profile":{"documents":len(docs),"postgresql_indexed_documents":pg_count,
         "opensearch_indexed_documents":os_count,"synthetic_only":True,"locales":["en","ru","de"]},
      "correctness":{"acl_leakage":"0 observed for returned results",
         "all_locale_queries_nonempty":True,"query_hit_counts":query_counts,"parity":"not asserted"},
      "latency":{"postgresql_fts_warm":pg_warm,"opensearch_warm":os_warm},
      "concurrency_smoke":{"workers":20,"requests":100,
         "postgresql_seconds":run_concurrent("postgresql",20,100),
         "opensearch_seconds":run_concurrent("opensearch",20,100)},
      "limitations":["This is a 100k-document synthetic smoke, not the approved 100 sustained/500 burst benchmark.",
        "PostgreSQL uses the simple configuration; Russian morphology/relevance is not evaluated.",
        "No production ACL adapter, real data, HLA schema, write/revocation propagation, EXPLAIN review or numeric SLO is tested.",
        "Results are environment-specific and do not select an engine."]}
    Path("artifacts").mkdir(exist_ok=True)
    Path("artifacts/p07-search-benchmark-result.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
    conn.close()

if __name__=="__main__": main()
