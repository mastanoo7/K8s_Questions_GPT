# Istio Observability Questions

1. An Istio observability pipeline fails to collect sidecar metrics after a mesh upgrade. What steps do you take to determine whether the problem is in Envoy stats, Prometheus scraping, or Istio telemetry configuration?
2. A service mesh trace shows missing spans at the gateway boundary. How do you debug the gateway tracing configuration and validate whether the issue is on the client or server side?
3. Istio telemetry logs are overwhelmed during a peak event and cause metric ingestion lag. What architecture changes do you propose to preserve observability while reducing load?
4. A production alert fires because `istio_requests_total` is missing for a critical service. How do you determine whether the collection is broken or the service is actually not receiving traffic?
5. A new Istio VirtualService rule causes dashboards to display incorrect request distribution. How do you reconcile the expected route split with the telemetry data?
6. An observability gap appears only for services injected with sidecars in a specific namespace. What debug path do you follow for injection config and namespace-level telemetry settings?
7. A mesh telemetry backend is failing because the sidecars are emitting unrecognized metrics names after a config change. How do you validate the metric schema and the relevant Istio adapter configuration?
8. Prometheus scraping of Istio control plane pods begins failing due to target label changes. How do you recover the scrape config and ensure the control plane remains observable?
9. An Istio deployment uses distributed tracing, but one region’s traces are dropped at the collector. What network and exporter checks do you perform to find the cause?
10. A production service is missing envoy access logs for requests routed through a gateway. How do you verify sidecar and gateway log configuration and explain the absent logs?
11. A mesh telemetry platform hits large query latency because the metric cardinality increased after a mesh rollout. How do you contain the cardinality growth while preserving essential mesh telemetry?
12. A production incident reveals that Istio proxy logging level was changed to DEBUG and the observability stack is overloaded. How do you restore normal levels and validate lessons learned?
13. There is an outage in the Istio telemetry pipeline during a control plane failover. How do you maintain visibility across the failover and verify metrics continuity?
14. A compliance request requires login audit events from Istio gateways. How do you configure and validate the proxy-level logging to satisfy the requirement?
15. A new `Telemetry` API change causes one sidecar deployment to stop exporting metrics. How do you identify the incompatibility and implement a resilient rollout?
16. An Istio observability alert is failing to trigger because the rule is evaluating on the wrong time series. How do you correct the label selectors and improve operational signal quality?
17. A production tracing pipeline is showing lots of orphaned spans after a mesh config change. How do you identify the source and restore trace completeness?
18. A monitoring stack is missing Istio control plane health metrics after a namespace label update. Which targets and service discovery rules do you repair?
19. A large-scale Istio mesh uses distributed logs and one collector cluster is overloaded. How do you design log sharding and throttling for the mesh observability pipeline?
20. An Istio mesh upgrade changed the logging format and dashboards stopped working. How do you update the observability tooling and avoid future format breakage?
21. A production incident reveals that Istio metrics are not being propagated to the central Prometheus. How do you trace the exporter pipeline and restore the missing metrics?
22. A custom Istio mixer-like policy is dropping telemetry events. How do you inspect the policy execution path and recover the telemetry flow?
23. A service mesh requires retention of all request traces for security audits. What Tempo or tracing architecture do you choose to support this need without overwhelming storage?
24. An Istio ingress gateway is emitting incorrect response codes in logs. How do you correlate log entries with gateway routing config and application behavior?
25. A multi-cluster Istio observability architecture is missing cross-cluster service metrics. How do you verify the remote cluster exporters and global scrape configuration?