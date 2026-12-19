#!/usr/bin/env python3
"""Additional isolated SQLite probes for HLA P-07; synthetic schema only."""
import json, os, sqlite3, sys, tempfile

def expect_error(fn, allowed=(sqlite3.IntegrityError, sqlite3.OperationalError)):
    try:
        fn()
    except allowed as exc:
        return type(exc).__name__
    raise AssertionError("expected constraint/locking error, operation succeeded")

def hierarchy():
    c=sqlite3.connect(":memory:"); c.execute("pragma foreign_keys=on")
    c.executescript("""
    CREATE TABLE node(id TEXT PRIMARY KEY,parent_id TEXT REFERENCES node(id));
    CREATE TRIGGER no_cycle BEFORE UPDATE OF parent_id ON node WHEN NEW.parent_id IS NOT NULL BEGIN
      SELECT CASE WHEN NEW.parent_id=NEW.id OR EXISTS(
        WITH RECURSIVE descendants(id) AS (
          SELECT id FROM node WHERE parent_id=NEW.id
          UNION ALL SELECT n.id FROM node n JOIN descendants d ON n.parent_id=d.id
        ) SELECT 1 FROM descendants WHERE id=NEW.parent_id
      ) THEN RAISE(ABORT,'hierarchy cycle') END;
    END;""")
    c.executemany("insert into node(id,parent_id) values(?,?)",[("a",None),("b","a"),("c","b"),("x",None)])
    err=expect_error(lambda:c.execute("update node set parent_id='c' where id='a'"))
    c.execute("update node set parent_id='x' where id='c'")
    return f"cycle rejected ({err}); valid reparent accepted"

def deferred_no_action():
    c=sqlite3.connect(":memory:"); c.execute("pragma foreign_keys=on")
    c.executescript("""CREATE TABLE p(id INTEGER PRIMARY KEY);
    CREATE TABLE ch(id INTEGER PRIMARY KEY,pid INTEGER REFERENCES p(id) ON DELETE NO ACTION DEFERRABLE INITIALLY DEFERRED);
    INSERT INTO p VALUES(1); INSERT INTO ch VALUES(1,1);""")
    c.execute("begin"); c.execute("delete from p where id=1")
    err=expect_error(lambda:c.commit()); c.rollback()
    return f"deferred NO ACTION rejected at commit ({err})"

def restrict_now():
    c=sqlite3.connect(":memory:"); c.execute("pragma foreign_keys=on")
    c.executescript("""CREATE TABLE p(id INTEGER PRIMARY KEY);
    CREATE TABLE ch(id INTEGER PRIMARY KEY,pid INTEGER REFERENCES p(id) ON DELETE RESTRICT DEFERRABLE INITIALLY DEFERRED);
    INSERT INTO p VALUES(1); INSERT INTO ch VALUES(1,1);""")
    c.execute("begin"); err=expect_error(lambda:c.execute("delete from p where id=1")); c.rollback()
    return f"RESTRICT rejected immediately ({err})"

def two_writer_lock():
    fd,path=tempfile.mkstemp(); os.close(fd)
    try:
        a=sqlite3.connect(path,timeout=0,isolation_level=None)
        b=sqlite3.connect(path,timeout=0,isolation_level=None)
        a.execute("pragma journal_mode=WAL")
        a.execute("create table t(id integer primary key)")
        a.execute("begin immediate"); a.execute("insert into t values(1)")
        err=expect_error(lambda:b.execute("begin immediate"))
        a.rollback(); a.close(); b.close()
        return f"concurrent writer contention surfaced as {err}; SQLite serializes writers"
    finally:
        os.unlink(path)

def fts5():
    c=sqlite3.connect(":memory:")
    c.execute("create virtual table docs using fts5(body, tokenize='unicode61')")
    c.execute("insert into docs(body) values(?)",("Научное знание и проверка гипотезы",))
    n=c.execute("select count(*) from docs where docs match 'знание'").fetchone()[0]
    assert n==1
    return "FTS5 available; Cyrillic token lookup returned one hit (not morphology/relevance validation)"

def savepoint():
    c=sqlite3.connect(":memory:")
    c.execute("create table t(x unique)"); c.execute("begin")
    c.execute("insert into t values(1)"); c.execute("savepoint s")
    c.execute("insert into t values(2)"); c.execute("rollback to s")
    c.execute("release s"); c.commit()
    rows=c.execute("select x from t order by x").fetchall()
    assert rows==[(1,)]
    return "savepoint rollback removed nested write while preserving outer transaction"

def main():
    checks=[]
    for name,fn in [
        ("SQLX-01 hierarchy cycle guard",hierarchy),
        ("SQLX-02 deferred NO ACTION timing",deferred_no_action),
        ("SQLX-03 RESTRICT immediate timing",restrict_now),
        ("SQLX-04 concurrent writer serialization",two_writer_lock),
        ("SQLX-05 FTS5 Cyrillic token smoke",fts5),
        ("SQLX-06 savepoint rollback isolation",savepoint),
    ]:
        try: checks.append({"id":name,"status":"PASS","detail":fn()})
        except Exception as exc: checks.append({"id":name,"status":"FAIL","detail":f"{type(exc).__name__}: {exc}"})
    result={"run":"P07-SQLITE-EXTENDED-001","python":sys.version.split()[0],
            "sqlite":sqlite3.sqlite_version,
            "scope":"synthetic isolated probes only; not HLA schema validation",
            "checks":checks,"passed":sum(x["status"]=="PASS" for x in checks),
            "failed":sum(x["status"]=="FAIL" for x in checks)}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 1 if result["failed"] else 0
if __name__=="__main__": raise SystemExit(main())
