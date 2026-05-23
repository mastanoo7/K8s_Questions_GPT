# Kubernetes High Availability Questions

1. Your enterprise cluster requires five nines availability for the control plane. What architecture and deployment patterns do you propose for etcd, API servers, and controller-manager to achieve this while avoiding single points of failure?
2. A production outage occurred after a single control plane node failed in a multi-hosted self-managed cluster. How do you investigate the failure and what HA design changes do you recommend?
3. The cluster is using a 3-node etcd quorum but loses availability after a single region network partition. How do you assess whether the quorum placement should be changed and what failover policy you would apply?
4. A StatefulSet loses its leader after a node failure and fails to fail over due to pod anti-affinity. How do you adjust HA settings to preserve availability while respecting topology constraints?
5. A service mesh control plane is deployed in a single availability zone and becomes unavailable during a zone outage. What HA and multi-zone design changes do you need for production-grade mesh reliability?
6. A production cluster experiences cascading failures because critical addons are deployed as single replicas. How do you identify and harden those components for HA without excessive resource waste?
7. A load balancer health check is intermittently marking API servers unhealthy during a maintenance window. How do you verify the HA proxy configuration, ready status, and API server pod lifecycle to avoid false failure detection?
8. A cluster with mixed node types suffers from uneven pod distribution after a node group failure. What scheduler and topology strategies improve HA for enterprise workloads?
9. A high availability plan for Prometheus is failing because remote write targets are not receiving data when one replica is lost. How do you redesign observability HA to avoid single points of failure?
10. Your HA cluster is using a single etcd pod per node and persistent disks with local storage. What are the risks and how do you correct the architecture for reliable control plane persistence?
11. A production outage shows that kube-controller-manager leader election is misconfigured. How do you verify the leader election locks and ensure only one active controller-manager can operate in HA mode?
12. A service deployment with `maxUnavailable: 0` still loses availability during node replacement. How do you reconcile pod disruption budgets, rollout strategy, and cluster capacity for truly resilient upgrades?
13. A control plane HA design relies on in-cluster load balancing, but DNS updates are lagging. How do you ensure reliable API server traffic routing across failures and upgrades?
14. A multi-cluster architecture needs HA for both east-west service mesh and north-south ingress. What redundancy and failover patterns do you apply across clusters and regions?
15. A large-scale cluster has an HA proxy in front of the API servers that intermittently becomes the single point of failure. How do you validate the proxy layer and remove the dependency?
16. A storage HA failure occurs when two nodes sharing a PV fail simultaneously. How do you design a storage topology that avoids such correlated failure modes?
17. A production cluster has no fallback for kubelet outage on worker nodes. What node-level HA patterns do you recommend to preserve workload availability during node maintenance or failure?
18. A custom operator is deployed with a single replica and becomes the root cause of an outage. How do you harden operator deployment for HA and prevent reconciliation gaps?
19. A failure in the network fabric causes a subset of nodes to lose access to the API server while still running pods. How do you build HA for API connectivity and node health detection?
20. A cluster upgrade plan must preserve HA for critical workloads across control plane and worker node changes. Which failure modes do you explicitly guard against in your upgrade playbook?
21. A compliance review demands HA across multiple control plane failure domains. How do you define acceptable failure domains and validate them in a production cluster?
22. A load balancing architecture for multi-cluster failover depends on advertising a single VIP. What are the HA risks and how do you improve the design for enterprise scale?
23. A service mesh ingress gateway is deployed in an HA pair but fails when one pod is evicted due to node pressure. How do you ensure the mesh ingress remains available during node disruptions?
24. A production cluster uses a single scheduler backup. How do you evaluate scheduler HA options and recover if the active scheduler fails?
25. A global enterprise platform requires HA for both data plane and control plane across regions. What coordinated monitoring and recovery processes support that operational requirement?