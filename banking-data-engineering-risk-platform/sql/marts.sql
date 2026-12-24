CREATE VIEW IF NOT EXISTS mart_daily_cashflow AS
SELECT event_date, COUNT(*) AS transactions,
       SUM(CASE WHEN direction='credit' THEN amount_vnd ELSE 0 END) AS inflow_vnd,
       SUM(CASE WHEN direction='debit' THEN amount_vnd ELSE 0 END) AS outflow_vnd,
       SUM(CASE WHEN direction='credit' THEN amount_vnd ELSE -amount_vnd END) AS net_flow_vnd
FROM fact_transaction GROUP BY event_date;
CREATE VIEW IF NOT EXISTS mart_portfolio AS
SELECT snapshot_date, COUNT(*) AS loans, SUM(outstanding_vnd) AS outstanding_vnd,
       SUM(CASE WHEN dpd>=30 THEN outstanding_vnd ELSE 0 END) AS dpd30_vnd,
       SUM(CASE WHEN dpd>=90 THEN outstanding_vnd ELSE 0 END) AS dpd90_vnd,
       1.0*SUM(CASE WHEN dpd>=30 THEN outstanding_vnd ELSE 0 END)/NULLIF(SUM(outstanding_vnd),0) AS dpd30_ratio,
       1.0*SUM(CASE WHEN dpd>=90 THEN outstanding_vnd ELSE 0 END)/NULLIF(SUM(outstanding_vnd),0) AS dpd90_ratio
FROM fact_loan_snapshot GROUP BY snapshot_date;
CREATE VIEW IF NOT EXISTS mart_segment AS
SELECT l.snapshot_date,c.segment,COUNT(*) AS loans,SUM(l.outstanding_vnd) AS outstanding_vnd,
       SUM(CASE WHEN l.dpd>=30 THEN l.outstanding_vnd ELSE 0 END) AS dpd30_vnd
FROM fact_loan_snapshot l JOIN dim_customer c USING(customer_id)
GROUP BY l.snapshot_date,c.segment;
