# Tempo Questions

1. A Tempo ingestion pipeline starts dropping traces during a traffic spike. How do you debug the collector, ingester, and storage backend to identify the bottleneck?
2. A production tracing system is missing spans for one service. What steps do you take to validate the instrumentation, trace headers, and Tempo ingestion path?
3. Tempo query performance is slow after enabling an external storage backend. How do you determine whether the issue is storage latency, query frontend load, or trace compaction?
4. A compliance request requires trace data retention for a longer period than currently configured. How do you update the Tempo storage architecture and validate ongoing performance?
5. Tempo is experiencing memory pressure in the distributor during producer burst traffic. What tuning and architecture changes do you apply to handle bursty trace load?
6. A production incident reveals that Tempo is not honoring sampling configuration for a critical service. How do you verify the sampling settings and ensure the right level of trace coverage?
7. Tempo cannot resolve service names in traces from a new cluster. How do you reconcile service discovery labels and instrumentation configuration?
8. A Tempo backend deployment fails due to incompatible storage plugin versions during an upgrade. How do you recover the tracing stack and plan the upgrade safely?
9. Trace queries for a given transaction return partial data. How do you inspect the trace IDs, shard assignment, and storage health to recover complete traces?
10. Tempo is dropping traces because the write path is blocked by a backend auth failure. How do you restore auth and validate trace continuity?
11. A production rollout adds a collector and the tracing service starts reporting duplicate spans. How do you identify the source of duplication and correct the pipeline?
12. Tempo query frontend returns stale data after a deployment. What cache and replication issues might cause this and how do you fix them?
13. A distributed tracing pipeline fails because the backend storage uses incompatible bucket naming. How do you reconcile the storage schema and restore trace ingestion?
14. Tempo is generating large trace payloads and the query frontend is timing out. How do you tune the tracing pipeline and reduce the payload impact?
15. A production incident reveals that traces are missing from one region after network partitions. How do you design the tracing architecture for cross-region resilience?
16. A Tempo collector uses a deprecated exporter protocol and stops receiving spans. How do you update the collector and maintain trace continuity?
17. A demand for higher fidelity tracing causes Tempo ingestion to surge. What scaling and cost tradeoffs do you evaluate to maintain production SLAs?
18. A trace search is returning incomplete spans due to inconsistent trace IDs across services. How do you debug instrumentation and the trace context propagation?
19. Tempo is rejecting writes because the backend storage quota is exceeded. How do you recover the pipeline and plan for better capacity management?
20. A security audit requires redacted trace fields in Tempo. How do you implement redaction while preserving operational usefulness for incidents?
21. A production migration moves Tempo to a new cluster and the tracing service loses access to the storage backend. How do you restore connectivity and validate the migration?
22. Tempo is failing to export traces to a downstream observability system due to certificate errors. How do you repair the TLS chain and restore the export path?
23. A critical incident is difficult to investigate because Tempo retention is too short. How do you adjust retention policies and trace collection to balance cost and insight?
24. Tempo ingestion latency increases during platform maintenance windows. How do you tune collector backpressure and maintain trace delivery.
25. A large-scale Tempo deployment is running out of index shards. How do you scale the storage and query infrastructure while preserving trace search consistency?