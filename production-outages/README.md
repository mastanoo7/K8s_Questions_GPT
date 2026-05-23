# Production Outages Questions

1. A critical production outage occurs because the Kubernetes API became unavailable after a control plane restart. How do you identify the root cause and restore api-server availability?
2. During an outage, a storage-backed StatefulSet cannot recover because PVC attachments remain in limbo. How do you unblock the recovery and what changes do you make to prevent recurrence?
3. A service outage is caused by a sudden `NodeNotReady` event on a set of worker nodes. How do you triage the node failure and recover running services with minimal impact?
4. A production incident reveals that CoreDNS is serving stale records and causing service discovery failures. How do you restore DNS correctness and validate the fix?
5. An outage is traced to a misconfigured network policy that blocked health checks. How do you correct the policy and make future policy changes safer?
6. A large service suffers from repeated `CrashLoopBackOff` errors during a peak load period. How do you diagnose whether the issue is application-specific or platform-induced?
7. A production outage follows a Helm upgrade that left resources in an inconsistent state. How do you recover the release and prevent partial upgrade failures?
8. A platform outage is caused by an overloaded Prometheus instance that is failing to alert. How do you regain monitoring and determine the root cause of the overload?
9. A production incident involves a service mesh routing misconfiguration that sent traffic to a deprecated endpoint. How do you repair the routing and avoid similar misconfiguration in future rollouts?
10. An outage occurs because the cluster autoscaler scaled down nodes below the required capacity. How do you restore capacity and adjust scale-down safeguards?
11. A critical production service fails during a sudden spike because its HPA is not reacting. How do you determine whether the problem is metric collection, HPA config, or backend readiness?
12. A data plane outage is traced to an Envoy configuration reload failure. How do you recover the proxy and validate the upstream health checks?
13. A production outage is caused by an expired TLS certificate on an ingress gateway. How do you recover traffic and simplify certificate management going forward?
14. A service becomes unavailable because the cluster scheduler is unable to place pods after a maintenance window. What scheduler and resource allocation issues do you investigate?
15. An outage event reveals missing RBAC permissions for a critical platform operator. How do you restore the operator and secure the permission model?
16. A production outage is triggered by a stateful application losing quorum after a node failure. How do you recover the application and make the stateful set more resilient?
17. A major outage occurs when a node pool upgrade causes nodes to fail bootstrap. How do you roll back the upgrade and analyze the root cause?
18. A production incident begins with corrupted etcd state. How do you recover the control plane and prevent future corruption?
19. A service outage is detected by an external load balancer but the pods appear healthy. How do you diagnose and recover the true application failure mode?
20. A production outage is caused by a GitOps drift that deployed incorrect configuration. How do you restore the desired state and improve drift detection?
21. A storm of `OOMKilled` failures leads to a platform outage. How do you stabilize the cluster and isolate the runaway workloads?
22. A major outage is due to cloud provider load balancer limits being hit. How do you restore access and architect around provider quotas?
23. An outage is caused by a production service depending on a deprecated API removed in a Kubernetes upgrade. How do you recover and plan the compatibility remediation?
24. A production outage spans multiple clusters because service discovery is inconsistent. How do you coordinate recovery and prevent cross-cluster fallout?
25. A critical service outage occurs during a disaster recovery failover. How do you validate the recovery path and ensure the failover process is corrected?