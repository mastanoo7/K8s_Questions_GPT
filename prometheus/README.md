# Prometheus Questions

1. Prometheus in production starts returning high query latencies and missed alerts during a traffic peak. How do you debug remote storage, scrape load, and query engine performance?
2. A production metric retention policy is changed and alerts begin firing unexpectedly because old series are still present. How do you reconcile retention, compaction, and alert rule behavior?
3. Prometheus scrape jobs for Istio control plane pods stop working after a namespace label change. What is your process to restore the scrape configuration and service discovery?
4. A large cluster has too many high-cardinality series from application labels. What mitigation strategies do you apply to prevent Prometheus performance collapse?
5. A Prometheus remote write endpoint is experiencing intermittent failures. How do you ensure the monitoring pipeline remains reliable while troubleshooting the backend?
6. Prometheus is missing critical metrics because the kubelet `metrics-server` endpoint is blocked by a network policy. How do you identify and correct the gap?
7. A production outage occurs because Prometheus alerting rules were not synchronized after a GitOps change. How do you recover the alerting state and prevent future divergence?
8. Prometheus is using too much disk due to write-ahead log growth. What tuning knobs do you adjust to stabilize the storage while preserving alerting data?
9. A Grafana dashboard shows stale metrics and the Prometheus targets appear healthy. What additional signals do you inspect to find the delay in metric ingestion?
10. A Prometheus federation setup stops receiving metrics from remote clusters. How do you validate federation configuration and cross-cluster connectivity?
11. A query in Prometheus regularly times out in production. What query performance tools and dataset analysis do you use to optimize the rule?
12. Prometheus scrape failures occur only during rolling cluster maintenance. How do you design scrape resilience and retry behavior for production stability?
13. An alert rule is triggering unexpectedly because of a counter reset in the application. How do you rewrite the rule to survive reset behavior and still capture outages?
14. A Prometheus instance loses alert delivery because the alertmanager config is invalid. How do you verify alertmanager health and restore notification delivery quickly?
15. A production system requires high availability for Prometheus with active/passive replicas. What architecture and synchronization mechanisms do you choose to prevent split-brain?
16. Prometheus is failing to scrape some pods because the service account token volume is missing. How do you diagnose the token mounting and fix the auth flow?
17. A monitoring regression shows that Prometheus no longer captures node pressure metrics after kubelet changes. How do you reconcile the endpoint changes and fix the alerting coverage?
18. A production compliance requirement demands immutable metric labels for long-term storage. How do you manage label stability and avoid cardinality explosion?
19. Prometheus is ingesting metrics from developer namespaces and causing overload. How do you implement scoping or relabeling controls to limit the impact?
20. A remote write backend is slowing down due to schema mismatch. How do you adjust the Prometheus configuration to support the backend while preserving data fidelity?
21. A Prometheus instance is being flooded with metrics from a buggy exporter. How do you throttle or filter the exporter without breaking necessary observability?
22. An alert rule references a metric that no longer exists after a deployment. How do you safely retire the rule and verify the remaining alerting coverage?
23. A performance improvement plan requires reducing Prometheus CPU usage. What tradeoffs do you consider in job intervals, scrape configs, and query resolution?
24. A production alert is missing because the label names differ between environments. How do you standardize metric labels and normalize alert rules across clusters?
25. Prometheus scrape metrics for a stateful service are delayed due to DNS resolution issues. How do you determine whether the problem is service discovery, CoreDNS, or the scrape target itself?