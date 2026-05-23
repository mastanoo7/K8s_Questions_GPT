from pathlib import Path

base = Path('d:/K8s_Questions')
files = {
    'istio-security/README.md': '''# Istio Security Questions

1. Istio mTLS is enabled in strict mode and a production service begins failing because its sidecar certificate was not rotated. How do you identify the trust chain failure and restore connectivity without disabling mTLS?
2. A global enterprise mesh rejects traffic from a remote cluster due to mismatched Istio trust domains. How do you diagnose the domain mismatch and correct the cross-cluster certificate configuration?
3. A security incident reveals that an Istio ingress gateway is accepting requests without authorization from an external load balancer. What control plane and gateway policies do you inspect to close the exposure?
4. A deployment of Istio AuthorizationPolicy causes one tenant’s service to lose access to a shared backend. How do you debug policy evaluation order and ensure least-privilege access while preserving service continuity?
5. Your audit shows that Envoy sidecars are skipping JWT validation on a critical API route. What production checks do you perform to validate the Istio RequestAuthentication and AuthorizationPolicy pipeline?
6. An Istio authorization policy was misapplied because of label mismatch, and the service mesh routes were blocked. How do you recover the service and strengthen policy rollout safety?
7. A workload is unexpectedly permitted access after a new peer authentication policy was created. How do you determine whether the policy is being overridden by a global mesh policy or endpoint-specific settings?
8. Istio control plane pods are crash-looping after a new CNI network policy blocks their service account tokens. How do you trace the failure from Kubernetes RBAC to Istio identity provisioning?
9. A production mesh requires compliance logging for all inbound requests. What Istio telemetry and tracing configuration do you use to produce an auditable request trail without violating performance goals?
10. An Istio gateway certificate expires in one region and traffic fails. How do you restore the gateway quickly and design a resilient certificate rotation process to avoid future outages?
11. A security review finds that Istio sidecars are running as root on some nodes. How do you harden the sidecar deployment and validate that the mesh still supports all workloads?
12. A policy enforcement failure causes Istio to partially ignore namespace-level authorization. What configuration and resource precedence rules do you inspect to find the gap?
13. A malicious tenant attempts to bypass Istio mutual TLS by sending plaintext traffic to a mesh service. What Istio settings protect against this and how do you verify enforcement in production?
14. Your mesh uses Istio `PeerAuthentication` with permissive mode only during migration. One workload is still failing because it never received the proxy config. How do you identify the rollout issue and complete the migration safely?
15. An environment with strict Pod Security Standards must also support Istio sidecars. What security hardening steps do you take for the sidecar injection webhook and the proxy container security context?
16. An enterprise requires service-to-service access logs be retained for 12 months. How do you configure Istio and associated storage to meet this requirement while controlling cost?
17. A critical service is failing because the Istio control plane cannot validate xDS config from the pilot due to CA rotation. How do you restore the control plane and ensure future CA changes are rolled out safely?
18. A platform team wants to enforce TLS origination at the gateway but pass plaintext to internal services. How do you design the Istio policy and validate that the internal traffic path remains secure within the cluster?
19. A network security scan flags Istio sidecars listening on unexpected ports. How do you reconcile the scan findings with actual mesh traffic and adjust the deployment if needed?
20. An Istio-enabled application is failing because the `DestinationRule` TLS mode is inconsistent with the gateway config. How do you identify the mismatch and recover the route without taking the service offline?
21. A production incident is tied to sidecars accepting connections from an insecure gateway. What Istio configuration and mesh policy changes do you apply to enforce end-to-end security?
22. A compliance requirement demands all service-to-service TLS keys be rotated quarterly. How do you implement this in Istio and coordinate with workload restart behavior?
23. An Istio sidecar fails to start due to invalid admission webhook data in a restricted namespace. How do you debug the injection path and restore the namespace without weakening policy enforcement?
24. Your mesh uses Envoy external authorization and one region reports high latency due to auth server timeouts. How do you balance authorization availability with mesh security and avoid cascading failures?
25. A cluster-wide security policy requires disabling permissive routing in Istio. How do you validate the effect on legacy workloads and make the configuration change with minimal disruption?''',
    'istio-troubleshooting/README.md': '''# Istio Troubleshooting Questions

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
17. A production outage occurs because the Istio ingress gateway fails to mount its secrets. How do you recover the gateway and verify the certificate lifecycle?''',
}

for path, content in files.items():
    target = base / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding='utf-8')
print(f'Created {len(files)} remaining files')
