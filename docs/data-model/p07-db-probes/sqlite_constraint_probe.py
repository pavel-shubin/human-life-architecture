#!/usr/bin/env python3
"""SQLite engine behavior probe; synthetic in-memory schema only, not AZH production DDL."""
import json, sqlite3, sys

def main():
    c=sqlite3.connect(':memory:')
    c.execute('PRAGMA foreign_keys=ON')
    results=[]
    def add(name,ok,detail=None):
        row={'check':name,'status':'PASS' if ok else 'FAIL'}
        if detail: row['detail']=detail
        results.append(row)
    c.executescript("""
      CREATE TABLE parent(a TEXT NOT NULL,b TEXT NOT NULL,PRIMARY KEY(a,b));
      CREATE TABLE child(id TEXT PRIMARY KEY,pa TEXT,pb TEXT,
        FOREIGN KEY(pa,pb) REFERENCES parent(a,b) DEFERRABLE INITIALLY DEFERRED);
    """)
    c.execute('BEGIN')
    c.execute("INSERT INTO child VALUES('c1','p','1')")
    c.execute("INSERT INTO parent VALUES('p','1')")
    c.commit()
    add('composite deferred FK permits parent later in same transaction',True)
    c.execute('BEGIN')
    c.execute("INSERT INTO child VALUES('c2','missing','x')")
    try:
        c.commit(); add('deferred FK rejects unresolved reference at commit',False)
    except sqlite3.IntegrityError:
        c.rollback(); add('deferred FK rejects unresolved reference at commit',True)
    c.execute("CREATE TABLE subtype_xor(id TEXT PRIMARY KEY,kind TEXT,a TEXT,b TEXT,CHECK((kind='A' AND a IS NOT NULL AND b IS NULL) OR (kind='B' AND b IS NOT NULL AND a IS NULL)))")
    c.execute("INSERT INTO subtype_xor VALUES('x1','A','a',NULL)")
    add('subtype XOR accepts exactly one subtype',True)
    try:
        c.execute("INSERT INTO subtype_xor VALUES('x2','A','a','b')")
        add('subtype XOR rejects mixed subtype',False)
    except sqlite3.IntegrityError:
        add('subtype XOR rejects mixed subtype',True)
    c.executescript('CREATE TABLE siblings(id TEXT PRIMARY KEY,parent_id TEXT,active INTEGER); CREATE UNIQUE INDEX one_active_root ON siblings(active) WHERE parent_id IS NULL AND active=1;')
    c.execute("INSERT INTO siblings VALUES('r1',NULL,1)")
    try:
        c.execute("INSERT INTO siblings VALUES('r2',NULL,1)")
        add('partial unique root index rejects duplicate active root',False)
    except sqlite3.IntegrityError:
        add('partial unique root index rejects duplicate active root',True)
    c.execute('CREATE TABLE atomic_probe(id TEXT PRIMARY KEY)')
    c.commit()
    try:
        c.execute('BEGIN')
        c.execute("INSERT INTO atomic_probe VALUES('a')")
        c.execute("INSERT INTO atomic_probe VALUES('a')")
        add('duplicate key raises transaction error',False)
    except sqlite3.IntegrityError:
        add('duplicate key raises transaction error',True)
    c.rollback()
    add('rollback leaves no partial row',c.execute('SELECT count(*) FROM atomic_probe').fetchone()[0]==0)
    add('foreign_keys pragma enabled',c.execute('PRAGMA foreign_keys').fetchone()[0]==1)
    report={'engine':'SQLite '+sqlite3.sqlite_version,'python':sys.version.split()[0],'database':'in-memory synthetic only','results':results,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results)}
    print(json.dumps(report,indent=2))
    return 0 if report['failed']==0 else 1

if __name__=='__main__': raise SystemExit(main())
