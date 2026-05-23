# Cost Optimization Questions

1. A production Kubernetes cluster is overspending due to many idle workloads. How do you identify the waste and implement platform controls to reduce cost without harming availability?
2. The finance team requires cost allocation by namespace and application. How do you instrument Kubernetes resource usage and map it back to business units?
3. A platform migration to smaller instance types causes performance regressions. How do you balance the cost savings with the need for reliable production performance?
4. A service is using expensive high-performance storage but needs lower cost tiers. How do you evaluate whether the workload can tolerate a storage downgrade?
5. A production cluster autoscaler is adding nodes too aggressively. How do you tune the autoscaler and workload resource profiles to reduce unnecessary scale-up cost?
6. A large-scale observability stack is consuming disproportionate resources. What cost optimization strategies do you apply to monitoring and logging workloads?
7. A cloud provider invoice shows spikes from unused load balancers and external IPs. How do you audit Kubernetes service exposure and reclaim costs?
8. A company wants to implement pod-level resource limits for cost control, but some workloads need burst capacity. How do you design the resource model to balance cost and reliability?
9. A production environment uses many default `small` node types and suffers from fragmentation. How do you optimize node sizing and bin-packing for cost efficiency?
10. A cost review identifies expensive perpetual reserved instances that are underused. How do you assess whether the cluster can shift to on-demand or spot capacity safely?
11. A service mesh sidecar deployment is increasing monthly platform spend. How do you evaluate whether the service mesh can be optimized or partially disabled for low-risk workloads?
12. A cost optimization plan recommends reducing retention for logs and metrics. How do you decide the retention thresholds while preserving required operational visibility?
13. A production cluster uses many namespace-level quotas but not all are enforced. How do you improve quota governance to control cost and prevent waste?
14. A migration to a hybrid cloud model changes the cost structure for ingress traffic. How do you optimize ingress routing and egress patterns for lower cost?
15. A security audit requires more expensive encrypted storage. How do you balance the security requirement with the additional cost and justify the choice?
16. A cost optimization exercise reveals that projects are over-provisioned for CPU but not memory. How do you implement right-sizing with minimal service disruption?
17. A large application is scheduled on spot instances and experiencing preemption. How do you decide whether spot pricing is worth the operational risk for a production workload?
18. A cost governance review demands tagging consistency for Kubernetes workloads. How do you enforce tags and reconcile them with platform chargeback reports?
19. A production cluster has idle persistent volumes that still incur cost. How do you identify and reclaim unused storage safely?
20. A cost optimization plan includes consolidating clusters. What migration and reliability risks do you evaluate before reducing cluster count?
21. A platform team wants to use serverless node pools for bursty workloads. What operational tradeoffs do you evaluate before adopting serverless nodes in production?
22. A Kubernetes cluster is underutilized because of conservative resource requests. How do you shift to more efficient request sizing without increasing the risk of OOMKills?
23. A cost optimization plan includes consolidating clusters. What migration and reliability risks do you evaluate before reducing cluster count?
24. A production outage occurs after aggressively trimming resource limits. How do you restore stability and adjust the cost optimization plan?
25. A finance requirement demands reporting on cost per service within multi-cluster infrastructure. How do you design metrics and tooling to support that reporting?