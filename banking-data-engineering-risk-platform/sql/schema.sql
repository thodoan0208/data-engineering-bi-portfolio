PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS dim_customer (
  customer_id TEXT PRIMARY KEY, segment TEXT NOT NULL, region TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS dim_account (
  account_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL REFERENCES dim_customer(customer_id),
  product TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS fact_transaction (
  txn_id TEXT PRIMARY KEY, account_id TEXT NOT NULL REFERENCES dim_account(account_id),
  event_date TEXT NOT NULL, amount_vnd INTEGER NOT NULL CHECK(amount_vnd > 0),
  direction TEXT NOT NULL CHECK(direction IN ('credit','debit'))
);
CREATE TABLE IF NOT EXISTS fact_loan_snapshot (
  loan_id TEXT NOT NULL, snapshot_date TEXT NOT NULL,
  customer_id TEXT NOT NULL REFERENCES dim_customer(customer_id),
  outstanding_vnd INTEGER NOT NULL CHECK(outstanding_vnd>=0),
  dpd INTEGER NOT NULL CHECK(dpd>=0),
  PRIMARY KEY(loan_id,snapshot_date)
);
CREATE TABLE IF NOT EXISTS quarantine (
  event_key TEXT PRIMARY KEY, reason TEXT NOT NULL, payload TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS pipeline_audit (
  batch_id TEXT PRIMARY KEY, received INTEGER NOT NULL, inserted INTEGER NOT NULL,
  duplicate INTEGER NOT NULL, rejected INTEGER NOT NULL,
  CHECK(received=inserted+duplicate+rejected)
);
CREATE INDEX IF NOT EXISTS ix_txn_date ON fact_transaction(event_date);
CREATE INDEX IF NOT EXISTS ix_loan_date ON fact_loan_snapshot(snapshot_date);
