# Istio Security Questions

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
15. An enterprise requires service-to-service access logs be retained for 12 months. How do you configure Istio and associated storage to meet this requirement while controlling cost?
16. A critical service is failing because the Istio control plane cannot validate xDS config from the pilot due to CA rotation. How do you restore the control plane and ensure future CA changes are rolled out safely?
17. A platform team wants to enforce TLS origination at the gateway but pass plaintext to internal services. How do you design the Istio policy and validate that the internal traffic path remains secure within the cluster?
18. A network security scan flags Istio sidecars listening on unexpected ports. How do you reconcile the scan findings with actual mesh traffic and adjust the deployment if needed?
19. An Istio-enabled application is failing because the `DestinationRule` TLS mode is inconsistent with the gateway config. How do you identify the mismatch and recover the route without taking the service offline?
20. A production incident is tied to sidecars accepting connections from an insecure gateway. What Istio configuration and mesh policy changes do you apply to enforce end-to-end security?
21. A compliance requirement demands all service-to-service TLS keys be rotated quarterly. How do you implement this in Istio and coordinate with workload restart behavior?
22. An Istio sidecar fails to start due to invalid admission webhook data in a restricted namespace. How do you debug the injection path and restore the namespace without weakening policy enforcement?
23. Your mesh uses Envoy external authorization and one region reports high latency due to auth server timeouts. How do you balance authorization availability with mesh security and avoid cascading failures?
24. A cluster-wide security policy requires disabling permissive routing in Istio. How do you validate the effect on legacy workloads and make the configuration change with minimal disruption?
25. A critical production path is failing because an Istio `AuthorizationPolicy` denies traffic only when a request traverses the ingress gateway. How do you verify the policy scope and fix the denial without affecting internal service traffic?