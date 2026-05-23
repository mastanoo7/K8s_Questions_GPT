# Loki Questions

1. A Loki cluster is dropping log writes during a high-volume incident. How do you debug the ingestion path, index table pressure, and shard backpressure?
2. A production Loki deployment is unable to retrieve logs for one namespace. What steps do you take to verify label parsing, tenant isolation, and log source configuration?
3. Loki query latency spikes after a retention policy change. How do you diagnose the storage layer, index usage, and query performance tradeoffs?
4. A compliance requirement demands encrypted log storage, but Loki is configured with plaintext object storage. How do you change the architecture and migrate logs with minimal service impact?
5. Loki ingestion is failing because the log forwarder is sending malformed labels. How do you isolate the problematic source and restore safe ingestion in production?
6. A production Loki deployment is experiencing `chunk corrupted` errors. What recovery and operational steps do you take to restore search capability?
7. Loki is rejecting log streams after a tenant quota enforcement change. How do you debug the quota rules and reconcile the enforcement with production requirements?
8. A log query returns no results after a rolling upgrade of Loki components. What component-level checks do you perform to confirm the index and query frontends are healthy?
9. Loki is experiencing high object storage egress costs. What retention and indexing changes do you make to reduce cost while maintaining compliance?
10. A production deployment uses Loki with Promtail and some hosts are not shipping logs. How do you debug the host-level agent configuration and connectivity to Loki?
11. Loki is unable to recover from a failed index rebuild. What backup and restore procedures do you apply to preserve logs and resume search?
12. A horizontal scaling event causes Loki query frontends to return inconsistent results. How do you identify the stale cache or replication issue?
13. Loki tailing fails for a live incident because the query frontend is overloaded. What load-shedding or rate-limiting strategies do you use to restore live tailing?
14. A production issue occurs when Loki is configured with incorrect tenant limits and loses data. How do you identify the missing logs and prevent tenant misconfiguration in future.
15. Loki metrics show increased `ingester_handled_bytes`. What operational thresholds and resource changes do you consider to avoid ingestion bottlenecks?
16. A log forwarding pipeline is throttled because Loki is using too many label combinations. How do you reduce cardinality while preserving useful logs?
17. Loki is failing to archive old logs to object storage due to credential rotation. How do you restore the archive pipeline and validate the stored data?
18. A production incident reveals that Loki is not honoring the `read_timeout` setting and queries are timing out. How do you fix the configuration and improve query reliability?
19. A security audit requires log ingestion to be segmented by environment. How do you implement tenant-aware Loki configuration and verify isolation?
20. Loki is not scraping logs from Kubernetes events due to missing RBAC permissions. How do you fix the service account and restore event logging?
21. A production migration moves Loki from one storage backend to another. How do you ensure the index and chunk data are consistently migrated?
22. Loki query performance degrades after adding new labels to log streams. How do you determine whether the issue is query complexity, storage backend, or ingestion label growth?
23. A large-scale Loki instance has a persistent `frontend backlog` warning. What operational actions do you take to reduce backlog and restore query throughput?
24. An incident occurs because Loki can’t write to object storage after an access policy change. How do you recover the write pipeline and audit the storage permissions?
25. A production Loki deployment is failing only in one region due to clock skew on the nodes. How do you validate the impact on log timestamp ordering and restore consistency?