# Cloud migration and operations design (not deployed)

Local lab: CSV landing -> Python incremental ingestion -> SQLite dimensions/facts -> SQL marts -> CSV/dashboard. Unique keys enforce immutable transactions; audit and fact rows commit together. Retry a failed batch after rollback; repeated processed batch IDs are rejected. A fresh batch containing identical source transactions demonstrates deduplication.

Proposed AWS/NiFi architecture:
1. Authorized source extract lands in encrypted S3 raw prefix partitioned by ingestion date, with checksum/manifest.
2. NiFi validates schema and routes invalid rows to restricted quarantine; bounded retries, backpressure and dead-letter handling.
3. Load Redshift staging and transact deduplicated merges keyed by source transaction ID. Track batch ID, source offset, reconciliation and job timestamps.
4. Incremental watermark with overlap handles late arrivals; explicit CDC ordering/tombstones for mutable entities. Reconcile before advancing checkpoint. Replay from manifest; no exactly-once promise.
5. Publish marts after quality gates. Enforce read-only BI roles, encryption, credentials rotation, retention, masking, lineage and access reviews.
6. Future Kafka topic keyed by transaction ID and checkpointed consumer; test ordering, latency, recovery and realistic load before production.

Runbook: block downstream refresh on count or cashflow mismatch, quarantine spike or FK violation; isolate source batch, investigate, correct and replay. Use query plans, date pruning and load testing to optimize performance. No live AWS/NiFi/Kafka provisioned.
