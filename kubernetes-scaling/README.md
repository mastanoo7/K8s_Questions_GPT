# Kubernetes Scaling Questions

1. A deployed service begins throttling requests during a flash sale while the HPA is already at maximum replicas. How do you diagnose whether the problem is scaling policy, probe configuration, or application concurrency limitations?
2. In a global cluster, autoscaler nodes are not launched quickly enough to handle sudden traffic spikes. What production observations help you determine whether the delay is caused by cloud provider instance startup, scale-down cooldowns, or scheduling backpressure?
3. A stateful application requires burst capacity but cannot scale due to `PodDisruptionBudget` constraints. How do you redesign the scaling strategy to meet availability requirements without violating PDBs?
4. A service starts experiencing throttling after migrating from VPA recommendations. What tradeoffs do you evaluate between vertical scaling, container memory limits, and horizontal replicas in production?
5. Your cluster supports a high-frequency trading service and needs sub-minute scaling changes. What autoscaling architecture do you propose, and how do you ensure stability under unpredictable load?
6. During a major release, the cluster autoscaler enters a loop of adding and removing nodes. How do you debug the cluster autoscaler decisions, resource fragmentation, and unschedulable pod constraints?
7. A global SaaS platform seeks to scale workloads across regions while preserving consistency. What Kubernetes scheduling and service routing patterns do you recommend for production-scale traffic?
8. A scaling incident is triggered by a single noisy neighbor pod consuming shared node resources. How do you isolate the noisy workload and protect critical services without disrupting the cluster?
9. The HPA is configured with CPU utilization but ignores custom application throughput metrics. What debug process do you follow to validate metric collection, adapter compatibility, and scaling behavior?
10. A production service is using node selectors and cannot benefit from cluster autoscaling. How do you evaluate the constraints and migrate the workload to a more flexible scaling model?
11. A rolling deployment must maintain zero downtime while doubling replica count. What Kubernetes rollout and resource readiness strategies do you apply to avoid overload and flapping endpoints?
12. A sudden topology change causes pods to be scheduled on nodes with incompatible labels. How do you identify the selector mismatch and ensure autoscaler decisions respect node affinity for performance-sensitive workloads?
13. Your cluster experiences pod starvation due to pod topology spread constraints during scale-out. How do you balance even distribution with the need for rapid scaling in production?
14. A multi-cluster architecture uses local cluster autoscaling but fails to rebalance traffic after one cluster becomes overloaded. What cross-cluster traffic and capacity management patterns should be applied?
15. A production deployment uses several HPAs and one VPA in recommendation-only mode. How do you evaluate whether this combined approach is actually improving stability versus causing conflicting resource adjustments?
16. During a region-wide outage, scale-to-zero workloads fail to restart quickly enough. How do you ensure that critical services remain responsive while still benefiting from cost-based autoscaling?
17. A high-scale backend service ignores cluster autoscaler scale-up requests because all nodes are tainted as unschedulable. How do you trace the taint source and restore correct scaling behavior?
18. A company wants to move from fixed node pools to on-demand bursting nodes. What production challenges do you anticipate in terms of pod startup latency, node bootstrapping, and stateful workload readiness?
19. A scaling investigation reveals that many pods are blocked by `PodAffinity` constraints. How do you balance affinity/anti-affinity with autoscaler efficiency in large clusters?
20. A production rollout of new autoscaling policies causes increased tail latency. What metrics and tests do you use to validate scaling policy changes before applying them globally?
21. A service is configured with `horizontalPodAutoscaler` and `verticalPodAutoscaler` but does not scale. How do you inspect their interactions and metric sources to diagnose the problem?
22. A pod CPU limit causes the HPA to overshoot scaling because container CPU metrics are delayed. How do you reconcile limit-based scheduling with autoscaling responsiveness in production?
23. The cluster has multiple node groups with different instance types, and workloads are not being placed optimally. How do you diagnose provisioning decisions and improve scale balancing across node pools?
24. A production issue occurs when the cluster autoscaler cannot launch spot instances due to insufficient capacity. How do you devise a fallback strategy to maintain availability while navigating spot constraints?
25. Your enterprise platform requires a capacity planning process for Kubernetes growth. What real operational data and failure scenarios do you use to model future scaling demand?