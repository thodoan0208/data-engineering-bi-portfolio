# Data and metric contract

| Table | Grain | Keys / fields |
|---|---|---|
| dim_customer | One synthetic customer | customer_id, segment, region |
| dim_account | One synthetic account | account_id, customer_id, product |
| fact_transaction | One immutable movement | txn_id, account_id, event_date, amount_vnd, direction |
| fact_loan_snapshot | One loan per snapshot date | loan_id + snapshot_date, customer_id, outstanding_vnd, dpd |
| quarantine | One distinct rejected payload/reason | hashed key, reason, payload |
| pipeline_audit | One batch | received, inserted, duplicate, rejected |

Amounts are whole VND; movement amounts positive, signed by direction. Incoming minus outgoing money equals net cash flow, not revenue, profit or account balance. Snapshot balances nonnegative; DPD = days past due at snapshot date. DPD30 and DPD90 ratios are exposure-weighted delinquency shares, not official regulatory NPL. Zero denominator returns NULL. Segment stock metrics must be filtered to one snapshot date. Exact duplicates ignored, conflicts quarantined, repeated batch ID rejected. Real quarantine would require encrypted restricted storage and retention controls.
