# Istio Traffic Management Questions

1. A weighted canary rollout using Istio VirtualService sends a higher percentage of traffic to the old version than configured. How do you debug the traffic routing rules and gateway configuration?
2. A cross-region Istio deployment needs to fail over traffic gracefully when one cluster becomes unreachable. What traffic management and multi-cluster routing options do you recommend?
3. A production deployment of Istio destination rules causes stale endpoint resolution and intermittent 404s. How do you troubleshoot subset resolution and service discovery consistency?
4. A blue-green deployment with Istio gateway and virtual services is failing because the new version is not receiving traffic. What checks do you perform on gateway host matching, virtual service precedence, and service labels?
5. A traffic management regression causes requests to be routed to a deprecated service subset. How do you identify the offending Istio resource and roll back the route safely?
6. A production ingress gateway is configured with `port name` mismatches for HTTP/HTTPS and traffic drops as a result. How do you diagnose the gateway and service port naming issues?
7. A service is experiencing request spikes only from one Istio gateway. How do you determine whether the problem is gateway load balancing, route tables, or client DNS resolution?
8. A complex service mesh route uses header-based traffic splitting and it stops matching after a config change. How do you validate the header extraction and match conditions in the Istio VirtualService?
9. A policy-driven traffic shifting strategy is causing disruptions because Istio retries amplify errors. How do you tune retry and timeout policies for production stability?
10. A production environment requires zero-downtime switchovers between clusters using Istio. How do you design the routing and DNS strategy to support this requirement reliably?