# Kubernetes Observability Questions

1. A production outage began with missing alerts for a critical service because the Prometheus scrape config was not updated after a pod label change. How would you investigate the alert gap and ensure future config drift is detected?
2. Your observability team receives a report that request traces are missing for a service using OpenTelemetry. What production-level causes do you consider for instrumentation, collector pipeline drops, or backend ingestion throttling?
3. During a scaling event, Prometheus query latency spikes and dashboards become unusable. What tuning and sharding strategies do you apply while preserving infection-free alerting coverage?
4. A Grafana deployment is unable to render dashboards because Loki ingestion latency exceeds thresholds. How do you debug the pipeline from log producers to queries in a production cluster?
5. A distributed tracing pipeline shows missing spans only for cross-cluster calls. How do you validate service mesh propagation, sampling configuration, and exporter connectivity in a multi-cluster setup?
6. The cluster experiences false positives in `kube_pod_container_status_restarts_total` alerts because jobs are generating frequent restarts. How do you tune alert thresholds and differentiate critical failures from expected batch behavior?
7. Your team discovers an observability gap where audit logs from one region are not present in the central logging stack. What are the likely causes and how do you restore missing compliance data?
8. A production query in Prometheus returns partial data due to high cardinality of a service label. How do you identify the problematic labels and reduce cardinality without losing essential metrics?
9. A Loki cluster starts rejecting ingestion because it hit the maximum index size. What operational controls and retention policies do you implement to recover stability?
10. An enterprise service dashboard goes blank after a Grafana upgrade. What troubleshooting steps do you take to recover dashboards and verify backend compatibility with data sources?
11. Your observability platform is missing pod-level metrics after a kubelet version upgrade. How do you determine whether the issue is due to exporter changes, cAdvisor metrics API changes, or kubelet config drift?
12. An SLO breach occurred because alerting was suppressed by a maintenance window during a genuine outage. How do you improve incident detection and reduce manual suppression risk?
13. A production service is not generating traces because the OpenTelemetry collector is dropping batches during memory pressure. How do you adjust pipeline buffering, resource limits, and backpressure handling?
14. A compliance incident reveals that access to observability dashboards is not audited. What changes do you make to Grafana and Prometheus to satisfy enterprise audit requirements?
15. An application team reports that logs from one namespace have disappeared from Loki after a retention configuration change. How do you restore the missing logs and identify the configuration gap?
16. A multi-tenant observability stack is overloaded with metrics from developer namespaces. How do you enforce team-level governance, metric relabeling, and ingestion controls to contain cardinality growth?
17. Your cluster has an alerting rule that triggers on `kube_apiserver_request_duration_seconds` but ignores backend `503` spikes. How do you redesign the rule to capture real outage symptoms?
18. A production incident reveals that Prometheus service discovery is missing endpoints for a stateful workload. What service and endpoint conditions do you inspect to fix the scrape target issue?
19. A workload’s logs are missing from Loki because the sidecar cannot access the host filesystem. How do you validate the sidecar configuration, volume mounts, and node security restrictions?
20. A Grafana instance is failing to send notifications due to SMTP credential expiration. How do you recover notification delivery while ensuring incident response remains intact?
21. Your organization needs end-to-end observability for a hybrid cloud deployment. What architecture tradeoffs do you evaluate for data collection, storage locality, and network cost?
22. A production regression causes `tempo_span_count` to drop unexpectedly. How do you determine whether the tracing service itself is failing or the instrumentation is no longer emitting spans?
23. A distributed tracing pipeline shows huge latency between the collector and backend. What performance bottleneck do you investigate and how do you ensure production tracing remains reliable?
24. A security review requires redacted sensitive fields in logging pipelines. How do you implement this in Loki/OpenTelemetry while preserving debugging value and avoiding data loss?
25. A large-scale cluster experiences intermittent observability outages during peak traffic. How do you design a more resilient monitoring stack with backup scrape targets and failover alerting?