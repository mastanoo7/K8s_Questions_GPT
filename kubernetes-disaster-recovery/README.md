# Kubernetes Disaster Recovery Questions

1. A primary region suffers a full outage, and you must fail over production workloads to a secondary cluster. What are the key data consistency, DNS, and service discovery considerations in your failover plan?
2. A disaster recovery test reveals that etcd snapshots are not restorable due to version mismatch. How do you incorporate snapshot validation into your DR readiness process?
3. A production cluster loses quorum and the control plane becomes read-only. How do you safely recover the cluster without risking split-brain or data corruption?
4. A backup restore process recovers application manifests but misses namespace-scoped RBAC and NetworkPolicy objects. How do you ensure a complete cluster state recovery for production applications?
5. After a zone failure, a stateful service cannot reattach its persistent storage in the surviving zones. How do you recover the workload and what changes do you make to the storage topology for future resilience?
6. A DR run shows that your secondary cluster has stale image caches and cannot start pods fast enough. How do you optimize recovery for runtime image distribution and bootstrap speed?
7. A compliance audit requires documented recovery point objective (RPO) and recovery time objective (RTO). How do you translate Kubernetes operational behaviors into measurable RPO/RTO commitments?
8. A disaster event causes service mesh control plane loss in one region. How do you design backup mesh connectivity and restore east-west traffic after the control plane recovers?
9. Your production environment uses cross-cluster data replication and the DR failover caused duplicate writes. How do you prevent or reconcile write amplification during cluster recovery?
10. A DR simulation fails because the central GitOps repo is inconsistent with the cluster state. What reconciliation and validation checks do you add to make DR more reliable?
11. A node-level hardware failure impacts the only etcd pod in a self-hosted control plane. How do you restore quorum and what safeguards do you put in place for etcd pod placement?
12. A disaster recovery checklist reveals missing secrets in the restore path. How do you manage secret lifecycle and store critical secrets safely for DR restoration?
13. A production DR plan includes scaling down services in the target cluster, but this causes missing capacity. How do you adjust the plan to ensure service continuity while the target cluster recovers?
14. You find that your cluster's existing backed-up manifests do not include clusterwide resources like CRDs and `PodSecurityAdmission` policies. How do you augment the backup strategy to include these objects reliably?
15. A DR failover exercise reveals that the external load balancer failed to update DNS records. How do you automate failover DNS changes and validate them under production traffic?
16. A secondary cluster uses different storage classes and fails to mount critical volumes during DR. How do you align storage classes or design a cross-cluster compatibility layer?
17. A disaster event occurs during a running GitOps sync. How do you preserve configuration consistency and avoid applying partially reconciled manifests in the recovery cluster?
18. A large enterprise cluster requires regional disaster recovery with synchronous and asynchronous replicas. What operational tradeoffs do you document for performance, cost, and complexity?
19. A DR recovery reveals that the service mesh certificates in the secondary environment are expired. How do you provision and validate certificates during failover?
20. A production incident occurs because the failover cluster has outdated node labels, causing incorrect scheduling. How do you ensure cluster metadata parity across DR environments?
21. A DR exercise fails because the restore process does not recreate service endpoints in the correct order. What ordering and dependency rules do you enforce for production recovery?
22. A disaster scenario involves rotating the entire cluster while preserving active session state. What architectural patterns support this level of seamless recovery?