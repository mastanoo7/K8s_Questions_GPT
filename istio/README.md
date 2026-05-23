# Istio Questions

1. A production Istio control plane becomes unhealthy after a configuration change and data plane sidecars start failing to connect. How do you isolate whether the issue is in Pilot, Citadel, or Envoy bootstrap configuration?
2. Your service mesh is experiencing cascading 502 errors after a gateway certificate rotation. How do you validate the certificate chain, gateway configuration, and sidecar trust on the data plane?
3. During a high-traffic event, Istio telemetry and control plane API calls saturate the cluster. What strategies do you use to scale the Istio control plane and reduce sidecar injection pressure?
4. A production deployment of Istio causes some services to lose internal DNS resolution. How do you determine whether the issue is in the sidecar DNS capture, `dnsPolicy`, or the underlying Kubernetes CoreDNS setup?
5. An Istio rollout triggers a partial mesh split where only some sidecars receive the updated config. How do you debug the rollout and ensure consistent configuration across the mesh?
6. A service behind Istio starts timing out only when requests traverse the ingress gateway. What Istio-specific and Kubernetes-level checks do you perform to locate the latency source?
7. A mesh sidecar injection failure leaves some pods without proxies in production. How do you detect the unset sidecars and recover the service without disrupting healthy workloads?
8. A security incident occurs because Istio mTLS is not enforced for internal traffic. How do you validate policy enforcement, trust domain settings, and mesh-wide coverage?
9. A production service uses Istio retries and gets duplicate requests leading to backend consistency issues. How do you adjust retry behavior and diagnose whether the issue is client-side or gateway-side?
10. A canary deployment with Istio destination rules results in unstable traffic splits. What do you inspect in the VirtualService, DestinationRule, and gateway configuration?
11. Istio pilot is restarting repeatedly in a production control plane. What logs and configuration states help you determine whether the problem is control plane resource exhaustion or invalid xDS updates?
12. A multi-cluster Istio environment loses east-west connectivity after a mesh expansion. How do you reconcile service entries, gateways, and mutual trust across clusters?
13. Your enterprise mesh operates with strict sidecar injection policies and one service fails because the webhook is rejecting valid pods. How do you debug the webhook admission flow and the service’s injection labels?
14. A service mesh update introduces a new telemetry format and breaks legacy tracing. How do you manage the transition while preserving production observability?
15. A production Istio mesh has inconsistent `DestinationRule` subsets and experiences service routing anomalies. What debugging process reveals whether the issue is config duplication, label mismatch, or gateway ordering?
16. A security review requires disabling permissive TLS mode in Istio. What operational checks ensure workloads can still communicate and the mesh policies remain valid?
17. A traffic surge reveals that Istio sidecar proxy CPU use is the dominant cost. How do you tune Envoy and Istio settings to reduce overhead while maintaining reliability?
18. A failure in Istio `Mixer`-style policy enforcement causes traffic to be blocked. What modern Istio control plane components do you inspect and how do you recover the service safely?
19. A production service shows 5xx errors only when a request crosses two Istio gateways. How do you validate gateway configuration, certificate trust, and route propagation?
20. A mesh policy rollout accidentally changes the `DestinationRule` subset labels for a critical service. How do you identify the misconfiguration and restore correct traffic routing?