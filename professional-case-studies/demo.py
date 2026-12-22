"""Synthetic, independently constructed examples; no employer data or code.
Run: python demo.py (Python 3.9+, standard library only).
"""
import json
import sqlite3
import unittest

def build():
    db = sqlite3.connect(":memory:")
    db.executescript("""
    PRAGMA foreign_keys = ON;
    CREATE TABLE sales_event(event_id TEXT PRIMARY KEY, agent TEXT NOT NULL,
       amount INTEGER NOT NULL CHECK(amount>=0), eligible INTEGER NOT NULL CHECK(eligible IN(0,1)));
    INSERT INTO sales_event VALUES ('e1','A',1000,1),('e2','A',500,0),('e3','B',800,1);
    CREATE TABLE commercial(period TEXT, channel TEXT, revenue INTEGER CHECK(revenue>=0),
        cost INTEGER CHECK(cost>=0), PRIMARY KEY(period,channel));
    INSERT INTO commercial VALUES ('2026-01','online',1000,600),('2026-01','retail',2000,1500),
        ('2026-02','online',1200,700),('2026-02','retail',1800,1250);
    CREATE TABLE finance_control(period TEXT PRIMARY KEY, revenue INTEGER);
    INSERT INTO finance_control VALUES ('2026-01',3000),('2026-02',2990);
    CREATE TABLE migration_source(record_id TEXT PRIMARY KEY, department TEXT);
    CREATE TABLE migration_target(record_id TEXT PRIMARY KEY, department TEXT);
    INSERT INTO migration_source VALUES ('r1','A'),('r2','B'),('r3','C'),('r4','C');
    INSERT INTO migration_target VALUES ('r1','A'),('r2','D'),('r3','C'),('r5','B');
    CREATE TABLE report_daily(day TEXT PRIMARY KEY, actual INTEGER, target INTEGER CHECK(target>=0));
    INSERT INTO report_daily VALUES ('2026-01-01',90,100),('2026-01-02',125,100),('2026-01-03',20,0);
    CREATE TABLE supplier_delivery(delivery_id TEXT PRIMARY KEY,supplier TEXT,
        ordered INTEGER CHECK(ordered>0), received INTEGER CHECK(received>=0 AND received<=ordered),
        on_time INTEGER CHECK(on_time IN(0,1)), unit_cost INTEGER CHECK(unit_cost>=0));
    INSERT INTO supplier_delivery VALUES ('d1','S1',100,100,1,5),('d2','S1',50,40,0,5),
        ('d3','S2',80,80,1,6);
    """)
    db.row_factory = sqlite3.Row
    return db

QUERIES = {
 "banking_incentive": """
 SELECT agent, SUM(amount) AS sales, SUM(CASE WHEN eligible=1 THEN amount ELSE 0 END) AS eligible_sales,
 SUM(CASE WHEN eligible=1 THEN amount*2/100.0 ELSE 0 END) AS illustrative_reward
 FROM sales_event GROUP BY agent ORDER BY agent""",
 "commercial_reconciliation": """
 SELECT c.period, SUM(c.revenue) AS revenue, SUM(c.revenue-c.cost) AS gross_profit,
 ROUND(100.0*SUM(c.revenue-c.cost)/NULLIF(SUM(c.revenue),0),2) AS margin_pct,
 f.revenue AS control_total, SUM(c.revenue)-f.revenue AS reconciliation_delta
 FROM commercial c LEFT JOIN finance_control f ON c.period=f.period
 GROUP BY c.period,f.revenue ORDER BY c.period""",
 "hr_migration_quality": """
 SELECT (SELECT COUNT(*) FROM migration_source) AS source_count,
 (SELECT COUNT(*) FROM migration_target) AS target_count,
 (SELECT COUNT(*) FROM migration_source s JOIN migration_target t USING(record_id)) AS matched,
 (SELECT COUNT(*) FROM migration_source s LEFT JOIN migration_target t USING(record_id)
 WHERE t.record_id IS NULL) AS missing,
 (SELECT COUNT(*) FROM migration_target t LEFT JOIN migration_source s USING(record_id)
 WHERE s.record_id IS NULL) AS unexpected,
 (SELECT COUNT(*) FROM migration_source s JOIN migration_target t USING(record_id)
 WHERE s.department IS NOT t.department) AS value_mismatches""",
 "reporting_variance": """
 SELECT day, actual,target,actual-target AS variance,
 ROUND(100.0*(actual-target)/NULLIF(target,0),2) AS variance_pct
 FROM report_daily ORDER BY day""",
 "supplier_performance": """
 SELECT supplier,SUM(ordered) AS ordered,SUM(received) AS received,
 ROUND(100.0*SUM(received)/NULLIF(SUM(ordered),0),2) AS fill_rate_pct,
 ROUND(100.0*AVG(on_time),2) AS on_time_delivery_pct,
 SUM(received*unit_cost) AS received_cost
 FROM supplier_delivery GROUP BY supplier ORDER BY supplier"""
}

def run(db):
    return {name: [dict(row) for row in db.execute(sql)] for name,sql in QUERIES.items()}

class Checks(unittest.TestCase):
    def setUp(self):
        self.db=build()
        self.results=run(self.db)
    def tearDown(self): self.db.close()
    def test_banking_totals(self):
        a,b=self.results["banking_incentive"]
        self.assertEqual((a["sales"],a["eligible_sales"],a["illustrative_reward"]),(1500,1000,20.0))
        self.assertEqual(b["illustrative_reward"],16.0)
    def test_duplicate_sales_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO sales_event VALUES ('e1','B',1,1)")
    def test_commercial_reconciliation_flags(self):
        rows=self.results["commercial_reconciliation"]
        self.assertEqual([r["reconciliation_delta"] for r in rows],[0,10])
        self.assertEqual(rows[0]["margin_pct"],30.0)
    def test_migration_counts_not_enough(self):
        r=self.results["hr_migration_quality"][0]
        self.assertEqual((r["source_count"],r["target_count"]),(4,4))
        self.assertEqual((r["matched"],r["missing"],r["unexpected"],r["value_mismatches"]),(3,1,1,1))
    def test_variance_and_zero_denominator(self):
        rows=self.results["reporting_variance"]
        self.assertEqual([r["variance_pct"] for r in rows],[-10.0,25.0,None])
    def test_supplier_weighted_fill(self):
        a=self.results["supplier_performance"][0]
        self.assertEqual((a["fill_rate_pct"],a["on_time_delivery_pct"],a["received_cost"]),(93.33,50.0,700))
    def test_impossible_receipt_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO supplier_delivery VALUES ('d4','S2',10,11,1,1)")

if __name__ == "__main__":
    db=build()
    try:
        print(json.dumps(run(db),indent=2))
    finally:
        db.close()
    status=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Checks))
    raise SystemExit(not status.wasSuccessful())
