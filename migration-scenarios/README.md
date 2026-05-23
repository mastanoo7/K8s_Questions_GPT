# Migration Scenarios Questions

1. A migration from one Kubernetes cluster to another is underway and workloads are failing to mount persistent storage in the target cluster. How do you isolate the storage compatibility issue and complete the migration?
2. A production application migration to a new service mesh fails because the mesh sidecars are not injected consistently. How do you identify the injection gap and restore the migration timeline?
3. A cluster migration requires moving from old CNI plugin to a new one. What failure modes must you plan for and how do you ensure the network migration is reversible?
4. A large-scale migration involves promoting a new Helm chart version across environments. How do you design the migration to avoid partial rollout failures and chart drift?
5. A migration to a new observability stack causes gaps in monitoring during the cutover. How do you maintain incident visibility while transitioning the observability components?
6. A production migration requires moving from one storage class to another without downtime. How do you orchestrate the PVC migration and preserve application data?
7. A migration from a single-region cluster to multi-region causes cross-region traffic failures. How do you adapt the architecture and validate service discovery during the migration?
8. A migration to a new cluster is blocked by deprecated Kubernetes API usage in manifests. What remediation path do you follow to make the workloads compatible with the destination cluster?
9. A migration to GitOps from manual deployment practices causes inconsistent resource ownership. How do you restore order and prevent conflicting changes during the migration?
10. A platform migration to a new Kubernetes version reveals unexpected runtime behavior in sidecars. How do you identify whether the issue is the new runtime, the sidecar, or the workload itself?
11. A business requires migrating a critical API with zero downtime. What blue/green or canary deployment strategies do you use to meet that requirement?
12. A migration of secrets management exposes the need for new RBAC rules. How do you update the secret retrieval path and verify the new permissions without exposing secrets?
13. A migration fails because the target cluster has different node labels and affinity rules. How do you reconcile scheduling constraints and complete the migration successfully?
14. A production migration involves changing ingress controllers. How do you protect external traffic while switching from one ingress to another?
15. A migration to a new storage backend requires a live data sync. What operational checks do you perform to ensure the sync is complete before cutover?
16. A migration from one monitoring stack to another requires preserving alert definitions. How do you translate and validate those definitions in the new stack?
17. A migration to a new cluster topology introduces different failure domains. How do you redesign HA and DR plans accordingly?
18. A production migration is delayed because the new cluster cannot run the same admission controllers. How do you reconcile platform policy differences with the migration requirements?
19. A migration to a hybrid cloud model exposes differences in service endpoint naming. How do you manage endpoint translation and minimize traffic disruption?
20. A container image registry migration causes image pulls to fail in production. How do you recover image access and verify the registry path for the migrated cluster?
21. A migration to a new GitOps operator reveals a discrepancy in sync behavior. How do you compare the operators and ensure consistent application deployment semantics?
22. A migration is blocked by a set of immutable fields in production workloads. How do you safely perform the required updates and maintain service continuity?
23. A migration to a new node class causes a subset of workloads to become unschedulable. How do you analyze the resource requirements and adjust the target node pool?
24. A production migration requires changing the cluster DNS suffix. How do you handle DNS updates for both services and clients without breaking traffic?
25. A migration exercise reveals that disaster recovery procedures were not valid for the target cluster. How do you update the DR plan and validate it before the final migration?