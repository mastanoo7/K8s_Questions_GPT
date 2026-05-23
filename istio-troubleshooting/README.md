# Istio Troubleshooting Questions

1. After an Istio upgrade, several services begin reporting `upstream connect error or disconnect/reset before headers. reset reason: connection failure`. How do you triage this with Envoy logs, VirtualService rules, and gateway configuration?
2. A production Istio mesh shows a high rate of `503` errors only for traffic leaving through the egress gateway. What should you inspect in the mesh and external service connectivity path?
3. An Istio sidecar fails to receive configuration updates and remains on stale routing rules. What control plane elements do you examine to restore xDS delivery?
4. A service behind Istio starts showing `503 upstream connect error` only after sidecar injection was enabled. How do you determine whether the issue is proxy bootstrap, cluster definition, or application readiness?
5. An Istio gateway is not forwarding traffic to the correct subset after a `DestinationRule` update. What troubleshooting steps help you find out whether the issue is route precedence or subset label mismatch?
6. Production tracing shows missing spans for some Istio virtual service routes. How do you debug whether the problem is with the proxy, tracer injection, or backend instrumentation?
7. Istio telemetry metrics suddenly stop emitting for a set of workloads. What components and logs help you identify whether the issue is in the Mixer replacement, Prometheus scraping, or proxy stats exposure?
8. A multi-cluster Istio mesh loses service discovery for one remote cluster after network instability. How do you restore connectivity and prove that the cross-cluster gateway and service entries are healthy?
9. A canary deployment using Istio aborts traffic shifts and the old version remains active. What logs and resources do you inspect to understand why the virtual service update did not take effect?
10. A production mesh shows high `pilot` CPU usage and Envoy config push queues growing. How do you diagnose the control plane pressure and prevent config storm amplification?
11. A service mesh sidecar is not injected into pods despite the namespace being labeled correctly. How do you debug the injection webhook and pod creation path in production?
12. Istio sidecars are crashing with `xDS resource not found` errors after a control plane failover. What recovery steps do you take and which cluster states are most important?
13. A production issue surfaces when gateway TLS termination works but backend mTLS fails. What configuration layers do you check to find the mismatch?
14. A debug run reveals that one Istio sidecar has an incorrect mesh ID. How do you isolate the source of the misconfiguration and repair the mesh identity for that workload?
15. An Istio `DestinationRule` rewrite is ignored after a configuration change. What is the likely cause and how do you validate the effective configuration exposed to Envoy?
16. A platform update changes the Istio `Sidecar` resource scope and traffic stops flowing for some services. How do you determine whether the issue is due to ingress/egress isolation or service entry rules?
17. A production outage occurs because the Istio ingress gateway fails to mount its secrets. How do you recover the gateway and verify the certificate lifecycle?
18. A service is arbitrarily failing after sending weight-based requests through a `VirtualService` header match. How do you debug problematic match conditions and expected request routing?
19. The Istio control plane is saturating all proxies with config pushes as new service entries are added. How do you debug the config dissemination path and avoid performance regression?
20. A new sidecar injection template is causing pods to restart on startup due to invalid environment variables. How do you identify the invalid injection payload and fix it in production?
21. The Istio ingress gateway is serving stale hosts after a gateway definition update. How do you validate whether the gateway or the external load balancer is caching outdated config?
22. A service with a health check path begins failing only from inside the mesh. How do you determine whether the request is being rewritten by Envoy or blocked by mesh policies?
23. An Istio configuration change inadvertently disables subset routing for a critical service. How do you trace the route definition and restore the expected canary traffic behavior?
24. A production mesh experiences `connection refused` from a remote cluster after a mesh expansion. What multi-cluster reconciliation steps do you take to restore east-west service discovery?
25. A service mesh tax service fails only when traffic originates from the ingress gateway, while internal calls work. How do you inspect gateway route, virtual service and destination rule configuration to isolate the failure?