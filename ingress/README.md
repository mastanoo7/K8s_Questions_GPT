# Ingress Questions

1. A production ingress controller begins returning `503` during peak traffic after a TLS secret rotation. How do you verify the secret lifecycle, ingress reloads, and backend service readiness?
2. Your ingress controller is deployed in a high-availability pair but one pod fails readiness checks during normal traffic. How do you diagnose the root cause and preserve ingress availability?
3. A migration to a new ingress class causes half of the routes to fail with `404`. What debug process do you use to determine whether the issue is ingress class selector, service annotations, or path rewriting rules?
4. A backend service behind an ingress is healthy in the cluster but still returns `502`. How do you validate the upstream endpoints, service port mapping, and ingress controller configuration?
5. A certificate chain misconfiguration causes HTTPS traffic to fail only for certain browsers. How do you identify the incorrect certificate in the ingress chain and remediate it in production?
6. An ingress controller upgrade changes the default client body size and breaks file upload services. What steps do you take to restore functionality and make the change visible to platform teams?
7. Your production ingress is rate limited unexpectedly after a WAF rule update. How do you determine whether the issue is at the ingress controller, external firewall, or application layer?
8. A blue-green deployment uses two ingress resources, but traffic is still split unevenly. What validation checks do you perform on backend weights, service selectors, and ingress routing rules?
9. A legacy workload relies on `rewrite-target` annotations and fails after ingress controller policy hardening. How do you reconcile the policy with the legacy route behavior?
10. A DNS failover occurs while ingress controller endpoints are being updated. How do you ensure the new ingress endpoints become healthy quickly and avoid stale DNS caching?
11. An ingress health check uses a path that only exists on the old version of an application. How do you correct the health check configuration and prevent future rollout issues?
12. A production cluster with a custom ingress controller suffers from memory leaks and pod restarts. How do you trace the work queue, config reloads, and memory usage patterns in the controller?
13. A service mesh ingress gateway is layered behind a standard ingress controller and traffic is being dropped. How do you debug the service mesh and ingress controller interaction at the edge?
14. A managed ingress service is failing because the load balancer no longer reaches pod ports. How do you verify service type, cloud provider config, and node port exposure?
15. A restrictive network policy blocks ingress-to-pod traffic for new services. How do you identify the service endpoints and policy rules causing the outage?
16. A production issue occurs when an ingress annotation controlling timeouts is ignored. What causes can you investigate in the controller and ingress spec?
17. Your ingress controller is configured with multiple TLS certificates and one route begins failing after a wildcard cert change. How do you troubleshoot certificate selection and SNI behavior?
18. An ingress controller uses a custom error page and fails to display it during certain failures. What part of the request pipeline do you inspect to restore the custom error behavior?
19. A cluster experiences `IngressClass` drift and routes are routed to the wrong controller. How do you detect the drift and fix the class assignment in production manifests?
20. A production outage is traced to hostPort conflicts from ingress controller pods. How do you detect the conflict and choose a safer deployment pattern?
21. A configuration change in the ingress controller causes the `default-backend` to be unreachable. How do you validate the default backend behavior and restore proper 404 handling?
22. A service behind ingress loses session affinity after a rollout. What settings and debugging steps do you use to restore sticky sessions without compromising availability?
23. An ingress controller starts rejecting requests because its custom health probe endpoint returns 500. How do you determine whether the probe, application, or controller config is the source of failure?
24. A production ingress is configured with external authentication and the auth service is unavailable. How do you mitigate the failure while preserving security posture?
25. A compliance requirement demands HTTPS-only ingress and strict redirect policies. How do you audit and validate the ingress resources to ensure no insecure routes remain?