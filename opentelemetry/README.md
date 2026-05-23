# OpenTelemetry Questions

1. A production OpenTelemetry collector is dropping telemetry data during peak load. How do you identify whether the issue is in receiver, processor, exporter, or resource constraints?
2. A service is not appearing in traces because its OpenTelemetry SDK is not exporting spans. What instrumentation and collector configuration checks do you perform?
3. OpenTelemetry metrics are missing for a subset of pods after a sidecar rollout. How do you debug the collector pipeline and pod-level exporter behavior?
4. A compliance requirement demands that certain attributes be redacted before telemetry leaves the cluster. How do you enforce this in OpenTelemetry while preserving useful observability?
5. A production issue is traced to an OpenTelemetry exporter retry storm. How do you tune exporter backoff and buffering to avoid cascading failures?
6. A new OpenTelemetry receiver configuration causes the collector to crash on startup. How do you isolate the invalid configuration and recover the collector quickly?
7. OpenTelemetry logs are being sent, but the backend reports malformed payloads. How do you debug the serialization and exporter format chain?
8. A hybrid-cloud deployment uses OpenTelemetry to send data to multiple backends. How do you architect the collector pipelines to avoid duplicate or inconsistent telemetry?
9. A production alert fires because OpenTelemetry resource attributes are inconsistent across services. How do you standardize service naming and resource detection?
10. OpenTelemetry trace sampling is too low for an intermittent production issue. How do you adjust sampling strategy without overwhelming the backend?
11. A new agent version changes OpenTelemetry semantic conventions and breaks dashboards. How do you manage the migration and preserve existing observability?
12. A collector deployment is failing because of metric scraping overload. What scaling and receiver tuning do you apply to stabilize the pipeline?
13. OpenTelemetry metrics are not being exported because the exporter credential rotated. How do you restore secure connectivity and validate the pipeline end to end?
14. A production incident requires correlation of logs, metrics, and traces. How do you ensure OpenTelemetry is producing consistent cross-cutting telemetry signals?
15. OpenTelemetry is writing too much span data and the storage backend is throttling. How do you reduce overhead with sampling, aggregation, and filtering?
16. A hybrid Kubernetes environment has inconsistent OpenTelemetry config across clusters. How do you unify collector configuration and maintain observability consistency?
17. A performance regression is traced to OpenTelemetry processing CPU usage. What resource and pipeline changes do you make to reduce collector overhead?
18. A production OpenTelemetry rollout is blocked by policy restrictions on egress destinations. How do you support the required observability while meeting network security controls?
19. The OpenTelemetry collector is failing to handle custom resource attributes. How do you debug the pipeline and ensure correct attribute propagation?
20. A security audit demands tenant isolation for OpenTelemetry data. How do you implement tenancy separation and validate the data access boundaries?
21. A new application service is not captured by distributed tracing because the service entry is missing. How do you identify and fix the missing instrumentation path?
22. OpenTelemetry is configured with a deprecated exporter and begins failing after an upgrade. How do you migrate the exporter with minimal production disruption?
23. A production event reveals missing host-level metrics from the OpenTelemetry agent. How do you ensure node-level telemetry is captured reliably in Kubernetes?
24. OpenTelemetry logs are delayed because the collector is overloaded. How do you prioritize telemetry and restore observability for critical services?
25. A large enterprise team wants to use OpenTelemetry for both development and production. How do you design the collector architecture to support both use cases without compromising production reliability?