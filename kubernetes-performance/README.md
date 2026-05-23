# Kubernetes Performance Questions

1. A large-scale runtime shows extreme tail latency after scaling a stateful service. How do you diagnose whether the performance issue is caused by Kubernetes scheduling, storage throughput, or application-level contention?
2. Your production cluster is experiencing control plane latency spikes when listing namespace-scoped resources. What performance bottlenecks do you investigate in API server cache, etcd, and admission controllers?
3. Node performance degrades after enabling a service mesh sidecar injection. How do you measure the overhead and optimize the deployment for production traffic?
4. A cluster with many small pods shows high overhead from kubelet pod churn. How do you identify churn sources and optimize workload packing without sacrificing availability?
5. The platform team observes a sudden increase in scheduler latency during peak deployment windows. What root cause paths do you follow for watch burst handling, cache sync, and custom scheduler extenders?
6. A production service becomes CPU bound after migrating from host networking to overlay networking. How do you evaluate the networking stack, CNI overhead, and container runtime performance impact?
7. A pod uses `Guaranteed` QoS but still experiences performance throttling. What diagnostics reveal whether the issue is resource cgroup limits, node contention, or misconfigured limits?
8. Prometheus remote write latency increases significantly under load. How do you optimize the ingestion path and address Kubernetes resource constraints for the monitoring stack?
9. A large enterprise cluster shows persistent disk I/O waits on etcd leader nodes. How do you determine whether the issue is due to storage performance, compaction backlog, or snapshot pressure?
10. A production application experiences jitter because of frequent pod restarts in a deployment. How do you separate Kubernetes scheduling delays from application recovery behavior?
11. A compute-intensive service is scheduled on burstable nodes and suffers degraded performance. How do you align node class selection and resource requests for predictable production throughput?
12. A service mesh deployment exhibits high connection setup latency during traffic spikes. What performance characteristics of Envoy and sidecar injection do you analyze?
13. The cluster uses dynamic provisioning for slow storage and application response times degrade. How do you correlate volume performance with pod latency and recommend a better storage tier?
14. A global cluster is suffering from cross-region latency in control plane communications. How do you assess the impact of network topology and design a more performant multi-region control plane?
15. A production issue arises from excessive Prometheus label cardinality causing slow queries. How do you address the problem and keep the monitoring stack responsive?
16. Your platform team needs to optimize CPU and memory utilization across thousands of pods. What performance management strategies do you use while avoiding noisy neighbor effects?
17. A revision of a service causes a 30% increase in container startup time in production. How do you determine whether the root cause is image bloat, startup probes, or underlying node bootstrapping?
18. A cluster is integrating a new observability sidecar and sees degraded pod performance. How do you balance pipeline visibility with application resource contention?
19. A storage performance regression begins after upgrading the CSI driver. How do you isolate Kubernetes-level changes from storage backend degradation?
20. A production environment uses large batch workloads and the scheduler places them on high-latency nodes. What criteria do you use to drive better placement for performance-sensitive and latency-sensitive workloads?
21. Your organization wants to reduce Kubernetes control plane CPU usage without losing reliability. What performance tuning options do you evaluate for API server, controller-manager, and scheduler?
22. A cluster with GPU workloads shows inconsistent scheduling and resource fragmentation. How do you troubleshoot the GPU scheduler lifecycle and optimize throughput?
23. A node-level cgroup configuration change causes pods to see reduced available CPU. How do you detect the change, measure its impact, and restore expected performance?
24. A high-traffic service is suffering from thread contention inside Envoy, causing latency spikes. How do you investigate and tune data plane thread and connection settings in production?
25. A platform incident reveals that cluster autoscaler decisions are causing performance regressions because nodes are destroyed too quickly. How do you optimize the node lifecycle for stable workload performance?