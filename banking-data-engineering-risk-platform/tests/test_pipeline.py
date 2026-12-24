import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from pipeline import connect,generate,ingest,run
class PipelineTest(unittest.TestCase):
    def setUp(self):
        self.con=connect(":memory:")
        self.con.execute("INSERT INTO dim_customer VALUES ('C1','Retail','South')")
        self.con.execute("INSERT INTO dim_account VALUES ('A1','C1','Current')")
        self.con.commit()
        self.row=("T1","A1","2025-01-01",1000,"credit")
    def tearDown(self): self.con.close()
    def test_valid(self):
        self.assertEqual(ingest(self.con,"a",[self.row])["inserted"],1)
    def test_dedup(self):
        r=ingest(self.con,"a",[self.row,self.row])
        self.assertEqual((r["inserted"],r["duplicate"]),(1,1))
    def test_conflict(self):
        r=ingest(self.con,"a",[self.row,(*self.row[:3],2000,"credit")])
        self.assertEqual(r["rejected"],1)
        self.assertEqual(self.con.execute("SELECT amount_vnd FROM fact_transaction").fetchone()[0],1000)
    def test_bad_account(self):
        self.assertEqual(ingest(self.con,"a",[("T2","A9","2025-01-01",100,"debit")])["rejected"],1)
    def test_bad_amount_and_date(self):
        r=ingest(self.con,"a",[("T2","A1","bad",100,"credit"),("T3","A1","2025-01-01",0,"debit")])
        self.assertEqual(r["rejected"],2)
    def test_batch_replay_rejected(self):
        ingest(self.con,"a",[self.row])
        with self.assertRaises(ValueError): ingest(self.con,"a",[self.row])
    def test_portfolio_ratio(self):
        self.con.executemany("INSERT INTO fact_loan_snapshot VALUES (?,?,?,?,?)",[("L1","2025-01-28","C1",100,30),("L2","2025-01-28","C1",200,0)])
        self.assertAlmostEqual(self.con.execute("SELECT dpd30_ratio FROM mart_portfolio").fetchone()[0],1/3)
    def test_full(self):
        with TemporaryDirectory() as tmp:
            q=run(Path(tmp)/"bank.db",Path(tmp)/"out")
            self.assertEqual(q["txn_count"],12000)
            self.assertEqual(q["loan_snapshot_count"],4200)
            self.assertTrue(q["cashflow_reconciled"])
            self.assertEqual(q["foreign_key_violations"],0)
            self.assertEqual(q["quarantine_unique"],3)
if __name__=="__main__": unittest.main()
