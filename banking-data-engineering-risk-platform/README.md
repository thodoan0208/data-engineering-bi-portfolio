# Banking Data Engineering & Risk Analytics Platform

**Tracy Doan | Banking Data Engineering | Independent portfolio lab**

A reproducible data platform prototype that ingests synthetic banking transactions, builds a dimensional warehouse, reconciles cash movements, and monitors delinquent loan balances. No employer data is used.

![Synthetic banking risk dashboard](reports/dashboard.svg)

## Verified local results

| Metric | Result |
|---|---:|
| Valid transaction facts | 12,000 |
| Loan balance snapshots | 4,200 |
| Replayed records deduplicated | 100 |
| Invalid/conflicting records quarantined | 3 |
| Cash-flow reconciliation | Passed |
| Foreign-key violations | 0 |
| Unit/integration tests | 8 passed |

These are simulated lab results, not bank performance or employer deliverables.

## Architecture

```mermaid
flowchart LR
 A[Synthetic sources] --> B[Raw CSV landing]
 B --> C[Python incremental ingestion]
 C -->|Valid| D[(SQLite warehouse)]
 C -->|Invalid or conflicting| Q[Quarantine and audit]
 D --> E[SQL marts]
 E --> F[CSV for Power BI]
 E --> G[SVG dashboard]
```

| Layer | Implemented locally | Production concept only |
|---|---|---|
| Ingestion | Python batches, replay deduplication | NiFi, CDC or Kafka |
| Storage | Local raw CSV, SQLite | S3, Redshift |
| Governance | FK checks, quarantine, reconciliation | IAM, KMS, access review |
| Serving | CSV marts, static dashboard | Power BI workspace |

Cloud infrastructure, real streaming and enterprise governance are **not deployed or tested**.

## Reproduce

Python 3.11+; run from this folder:

```bash
python -m venv .venv
# Windows: .venv/Scripts/activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python pipeline.py
python -m unittest discover -s tests -v
python dashboard.py
```

First run creates work/banking.db and raw CSVs. For a new run use python pipeline.py --db work/new.db; it refuses to overwrite a database. Source data comes from a fixed-seed generator.

## Deliverables

- [SQL schema](sql/schema.sql), [reporting marts](sql/marts.sql), [pipeline](pipeline.py), [tests](tests/test_pipeline.py)
- [Quality evidence](reports/quality.json), [audit](reports/pipeline_audit.csv), [test log](reports/test_log.txt)
- [Data contract and KPI definitions](docs/DATA_CONTRACT.md)
- [Cloud migration and operations design](docs/ARCHITECTURE.md)
- [Power BI build guide and DAX](docs/POWER_BI.md)
- [Vietnamese learning guide](docs/HUONG_DAN_VI.md)

**Limitations:** movement facts are not a double-entry ledger. Loan balances are snapshots on the 28th; never sum them across dates. No personal data, live credentials or employer records.
