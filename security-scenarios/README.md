# Security Scenarios Questions

1. A breach is detected because a privileged pod was deployed through a compromised Helm chart. How do you identify the compromised release and clean up the cluster safely?
2. A production security scan flags a public service with no ingress restriction. How do you remediate exposure and evaluate the impact on existing traffic?
3. A Kubernetes admission controller is blocking legitimate production deployments due to overly broad policy rules. How do you refine the policy without creating security gaps?
4. A service account token is leaked and used to access the cluster. What immediate containment actions do you take and how do you identify the blast radius?
5. A production cluster is running with unsecured etcd access in one region. How do you harden the etcd endpoint and verify that no unauthorized clients remain connected?
6. A network policy change accidentally blocks a security monitoring service. How do you restore the monitoring pipeline and ensure it remains protected?
7. A secret value is committed to GitOps by mistake. How do you remove it from the repo history and rotate the secret in production?
8. A security audit finds a hostPath volume is being used to access node credentials. How do you eliminate the abuse and secure the platform workload model?
9. A compliance requirement demands all Kubernetes audit logs be immutable. How do you implement immutable audit logging and ensure it meets the requirement?
10. A production cluster has mixed enforcement modes for Pod Security Standards across namespaces. How do you reconcile the modes and move toward uniform enforcement?
11. A security patch causes pod creation failures because the admission webhook has new restrictions. How do you roll out the patch without blocking critical workloads?
12. A cross-cluster security policy needs to prevent east-west unintended traffic flows. How do you implement the policy in a multi-cluster Kubernetes architecture?
13. A new operator requires host network access and security wants to deny it. How do you evaluate the operator’s need and propose a safer alternative?
14. A production incident reveals that service account permissions are too broad for a core platform operator. How do you tighten the role and validate that platform functionality remains intact?
15. A security audit finds containers running as root in several critical pods. How do you remediate the workloads and ensure the platform enforces non-root execution going forward?
16. A network policy fails to isolate a tenant because of a missing namespace selector. How do you identify the gap and secure the tenant boundary?
17. A Kubernetes secret is mounted in plain text to an application pod despite a secret management policy. How do you fix the configuration and prevent similar manifest mistakes?
18. A hybrid-cloud environment requires consistent security posture across clusters. How do you enforce consistent RBAC, network policies, and admission controls across the hybrid deployment?
19. A production monitoring team detects unauthorized API access from a load balancer health check. How do you secure the health checks and still allow valid monitoring traffic?
20. A service mesh security policy changes cause some workloads to lose connectivity. How do you diagnose the policy and restore secure routes without weakening enforcement?
21. A cluster-wide secret encryption requirement is introduced after an audit. How do you implement it without disrupting existing workloads and secrets?
22. A security incident involves a stale Kubernetes role binding that still grants excessive permissions. How do you discover and remediate stale permissions in the cluster?
23. A compliance requirement asks that all pods enforce read-only root filesystems. How do you roll that out across an existing production cluster with legacy workloads?
24. A production cluster is affected by a new CVE in a container runtime. How do you assess the exposure and remediate affected nodes and workloads?
25. A security scenario requires isolating the control plane from tenant workloads. What architectural patterns do you use to achieve this while preserving platform manageability?