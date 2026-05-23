# Multi-Cluster Questions

1. A multi-cluster Kubernetes deployment is failing because service discovery is inconsistent across clusters. How do you diagnose and standardize the discovery mechanism?
2. A production app is mis-routed because the cluster-local service name is duplicated in another cluster. How do you design namespacing or global service naming to avoid the conflict?
3. A multi-cluster failover causes stale DNS entries in the recovery cluster. How do you clean up the DNS state and restore correct traffic routing?
4. A production multi-cluster mesh is losing connectivity after a control plane upgrade in one region. How do you isolate the failure and restore east-west traffic?
5. A multi-cluster deployment requires centralized policy enforcement, but enforcement is inconsistent. How do you implement and validate the policy across all clusters?
6. A critical multi-cluster application must support disaster recovery. How do you architect the failover paths and test them for production readiness?
7. A multi-cluster GitOps setup is applying the wrong manifest version to one cluster. How do you debug the source mapping and correct the cluster assignment?
8. A production issue arises because multi-cluster ingress uses a backend that only exists in one cluster. How do you reconcile the ingress design and preserve global access?
9. A multi-cluster environment is experiencing leader election conflicts for a shared controller. How do you resolve the conflict and ensure a stable multi-cluster control plane?
10. A service is suffering from inconsistent security posture between clusters. How do you enforce aligned RBAC and network policy across the multi-cluster environment?
11. A multi-cluster tracing setup shows incomplete spans across cluster boundaries. How do you design the tracing architecture to preserve cross-cluster trace continuity?
12. A multi-cluster deployment has nodes with different resource capacities and scheduling behavior. How do you design workload placement and affinity to handle the heterogeneity?
13. A production incident occurs because multi-cluster synchronization is delayed. What mechanisms do you use to detect and recover from sync lag?
14. A multi-cluster system requires a shared secret across clusters. How do you securely distribute and rotate the secret without compromising isolation?
15. A cluster in the multi-cluster fleet is not receiving telemetry data. How do you verify the telemetry exporter and multi-cluster observability pipeline?
16. A multi-cluster mesh is failing because headless services are not resolved across clusters. How do you solve cross-cluster service discovery for stateful workloads?
17. A production requirement demands consistent image pull policies across clusters. How do you enforce and audit the policy across the fleet?
18. A multi-cluster deployment uses different Kubernetes versions and experiences API incompatibilities. How do you manage version skew and application compatibility?
19. A service in the multi-cluster setup is affected by inconsistent network latency between clusters. How do you design the architecture to minimize latency impact?
20. A multi-cluster environment is using centralized logging and one cluster’s logs are missing. How do you troubleshoot the log shipping path and restore visibility?
21. A multi-cluster deployment must support failover for a service mesh gateway. How do you architect the gateway and route failover across clusters?
22. A production multi-cluster upgrade is blocked by a resource quota mismatch. How do you align quotas and proceed safely with the upgrade?
23. A multi-cluster deployment uses cluster-specific annotations and this causes drift. How you manage annotation consistency while preserving necessary differences?
24. A service critical to business continuity must be deployed to multiple clusters. How do you coordinate the rollout and ensure consistent configuration across all targets?
25. A multi-cluster architecture must preserve a low-blast-radius model. What isolation and control plane design decisions do you make to achieve that?