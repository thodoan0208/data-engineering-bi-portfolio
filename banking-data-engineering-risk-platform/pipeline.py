"""Local, deterministic banking ETL lab. Amounts are integer VND; no actual customer data."""
import csv
import hashlib
import json
import random
import sqlite3
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def connect(path):
    con = sqlite3.connect(path)
    con.execute("PRAGMA foreign_keys=ON")
    for name in ("schema.sql","marts.sql"):
        con.executescript((ROOT/"sql"/name).read_text())
    return con

def generate(seed=42, customers=1000, transactions=12000):
    r = random.Random(seed)
    people = [(f"C{i:05}", r.choice(["Retail","Mass affluent","SME"]), r.choice(["North","Central","South"])) for i in range(customers)]
    accounts = [(f"A{i:05}",c[0],r.choice(["Current","Savings"])) for i,c in enumerate(people)]
    start = date(2025,1,1)
    events = [(f"T{i:07}",r.choice(accounts)[0],str(start+timedelta(days=r.randrange(180))),r.randrange(10,5000)*1000,r.choice(["credit","debit"])) for i in range(transactions)]
    loans=[]
    for i,c in enumerate(people[:min(700,customers)]):
        balance=r.randrange(10,500)*1_000_000
        dpd=0
        for m in range(1,7):
            dpd=max(0, dpd+r.choice([-30,0,0,0,0,15,30]))
            loans.append((f"L{i:05}",f"2025-{m:02}-28",c[0],max(0,balance-(m-1)*2_000_000),dpd))
    return people,accounts,events,loans

def validate(row, accounts):
    try:
        tid,aid,dt,amt,direction=row
        if not isinstance(tid,str) or not tid: return "missing_transaction_id"
        if aid not in accounts: return "unknown_account"
        if date.fromisoformat(dt).isoformat()!=dt: return "invalid_date"
        if type(amt) is not int or amt<=0: return "invalid_amount"
        if direction not in ("credit","debit"): return "invalid_direction"
    except (TypeError,ValueError): return "invalid_record"
    return None

def ingest(con, batch_id, rows):
    """Atomic incremental append; identical events deduplicate, conflicting keys quarantine."""
    prior=con.execute("SELECT received,inserted,duplicate,rejected FROM pipeline_audit WHERE batch_id=?",(batch_id,)).fetchone()
    if prior is not None: raise ValueError("batch ID already processed; use unique batch IDs")
    accounts={r[0] for r in con.execute("SELECT account_id FROM dim_account")}
    stats=dict(received=0,inserted=0,duplicate=0,rejected=0)
    with con:
        for row in rows:
            row=tuple(row)
            stats["received"]+=1
            reason=validate(row,accounts)
            if not reason:
                saved=con.execute("SELECT * FROM fact_transaction WHERE txn_id=?",(row[0],)).fetchone()
                if saved==row:
                    stats["duplicate"]+=1
                    continue
                if saved is not None: reason="conflicting_id"
            if reason:
                payload=json.dumps(row)
                key=hashlib.sha256((reason+payload).encode()).hexdigest()
                con.execute("INSERT OR IGNORE INTO quarantine VALUES (?,?,?)",(key,reason,payload))
                stats["rejected"]+=1
            else:
                con.execute("INSERT INTO fact_transaction VALUES (?,?,?,?,?)",row)
                stats["inserted"]+=1
        con.execute("INSERT INTO pipeline_audit VALUES (?,?,?,?,?)",(batch_id,*stats.values()))
    return stats

def export(con, out):
    out.mkdir(parents=True,exist_ok=True)
    for name in ("mart_daily_cashflow","mart_portfolio","mart_segment","pipeline_audit"):
        cur=con.execute(f"SELECT * FROM {name} ORDER BY 1,2")
        with (out/f"{name}.csv").open("w",newline="") as f:
            w=csv.writer(f); w.writerow([d[0] for d in cur.description]); w.writerows(cur)
    checks={
      "txn_count":con.execute("SELECT COUNT(*) FROM fact_transaction").fetchone()[0],
      "loan_snapshot_count":con.execute("SELECT COUNT(*) FROM fact_loan_snapshot").fetchone()[0],
      "quarantine_unique":con.execute("SELECT COUNT(*) FROM quarantine").fetchone()[0],
      "cashflow_reconciled":con.execute("SELECT SUM(CASE WHEN direction='credit' THEN amount_vnd ELSE -amount_vnd END) FROM fact_transaction").fetchone()[0]==con.execute("SELECT SUM(net_flow_vnd) FROM mart_daily_cashflow").fetchone()[0],
      "foreign_key_violations":len(con.execute("PRAGMA foreign_key_check").fetchall())
    }
    (out/"quality.json").write_text(json.dumps(checks,indent=2))
    return checks

def run(db=ROOT/"work"/"banking.db", out=ROOT/"reports"):
    db=Path(db); db.parent.mkdir(parents=True,exist_ok=True)
    if db.exists(): raise FileExistsError("Choose a new database or remove the previous generated database explicitly.")
    con=connect(db)
    try:
        customers,accounts,events,loans=generate()
        # Persist a raw landing layer before transformation. No real records or secrets.
        raw=db.parent/"raw"; raw.mkdir(exist_ok=True)
        entities=[("customers",("customer_id","segment","region"),customers),("accounts",("account_id","customer_id","product"),accounts),("transactions",("txn_id","account_id","event_date","amount_vnd","direction"),events),("loan_snapshots",("loan_id","snapshot_date","customer_id","outstanding_vnd","dpd"),loans)]
        for name,header,rows in entities:
            with (raw/f"{name}.csv").open("w",newline="") as f:
                w=csv.writer(f);w.writerow(header);w.writerows(rows)
        with (raw/"transactions.csv").open(newline="") as f:
            events=[(r["txn_id"],r["account_id"],r["event_date"],int(r["amount_vnd"]),r["direction"]) for r in csv.DictReader(f)]
        with con:
            con.executemany("INSERT INTO dim_customer VALUES (?,?,?)",customers)
            con.executemany("INSERT INTO dim_account VALUES (?,?,?)",accounts)
            con.executemany("INSERT INTO fact_loan_snapshot VALUES (?,?,?,?,?)",loans)
        ingest(con,"batch-001",events[:8000])
        ingest(con,"batch-002",events[8000:]+events[:100]+[("bad-1","A99999","2025-04-01",100,"credit"),("bad-2","A00001","2025-04-01",-100,"debit"),(*events[0][:3],events[0][3]+1000,events[0][4])])
        return export(con,Path(out))
    finally: con.close()

if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument("--db",type=Path,default=ROOT/"work"/"banking.db");parser.add_argument("--out",type=Path,default=ROOT/"reports")
    args=parser.parse_args();print(json.dumps(run(args.db,args.out),indent=2))
