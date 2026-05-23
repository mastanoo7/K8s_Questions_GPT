# GitOps Questions

1. A GitOps operator shows a large drift between the declared manifests and the actual cluster state. How do you investigate whether the drift is caused by manual changes, sync failures, or incompatible controller settings?
2. A production GitOps sync is stuck because a CRD is missing from the cluster. What recovery steps do you take to enable reconciliation while preserving service availability?
3. A GitOps pipeline applied a rollout that caused a `CrashLoopBackOff` on a critical service. How do you use GitOps history and cluster state to determine whether to revert or patch the rollout?
4. A GitOps sync policy is configured with automated prune and it deletes a live service unexpectedly. How do you adjust the policy and operational guardrails to reduce the risk of accidental drift cleanup?
5. A team reports that GitOps changes are not being propagated to one region’s cluster. How do you troubleshoot the GitOps controller, repo access, and reconciliation path under enterprise scale?
6. A security audit reveals that GitOps repo secrets are being stored in plaintext. How do you remediate the repo, update the operator configuration, and prevent future exposure?
7. A GitOps controller is reporting `Too many request` errors from the Kubernetes API during refresh. How do you tune the reconciliation frequency and mitigate API load in production?
8. A production outage occurs when GitOps attempts to reconcile a broken Helm release manifest. How do you restore the cluster to a consistent state and prevent unhealthy manifests from being applied automatically?
9. A GitOps deployment fails because the repository branch protection blocks automated commits. How do you align GitOps automation with enterprise governance without compromising stability?
10. A GitOps reconciliation loop is behaving badly because multiple operators are managing the same namespace. How do you detect and resolve operator overlap and ownership conflicts?
11. A GitOps alert fires because a cluster drift is caused by a manually applied patch that was not committed. How do you remediate the drift and improve change control?
12. GitOps sync fails on a large repository due to file path length and OS-specific limitations. How do you restructure the repository for scale and cross-platform compatibility?
13. A production rollback is needed but the GitOps operator has a stale state in its cache. What diagnostics help you confirm the real cluster state before executing a rollback?
14. A GitOps setup applies changes to multiple clusters and one environment fails due to missing secrets. How do you centralize secret management while preserving environment-specific values?
15. A GitOps operator is unable to recover from a failed sync because it cannot prune orphaned resources. What operational controls and cleanup strategies do you implement?
16. A GitOps audit requires tracking who approved and applied each production change. What metadata and process changes do you recommend for the GitOps workflow?
17. A service is stuck in `Pending` after GitOps synced it, because a required namespace label is missing. How do you correct the manifest and prevent similar label dependency issues?
18. A production incident shows the GitOps operator is applying changes from the wrong repository path. How do you diagnose the path configuration and restore the intended repo mapping?
19. A GitOps-based deployment pipeline creates too many simultaneous updates and overwhelms the cluster. How do you introduce batching or canary sync behavior to improve stability?
20. A security scan flags GitOps manifests that contain deprecated APIs. How do you detect deprecated resources before sync and remediate the affected environment?
21. A GitOps operator is down during a critical change window and cannot reconcile production state. How do you recover the cluster and what fallback controls do you put in place?
22. A repository change is reverted by a team but the cluster still reflects the original manifests. How do you identify the source of reconciliation lag and ensure the cluster catches up?
23. A compliance requirement demands immutability of production manifests. How do you enforce immutability in a GitOps workflow while still allowing emergency fixes?
24. A GitOps sync failure is traced to a repository secret rotation. How do you coordinate secret rotation with the operator and avoid extended outage windows?
25. A production GitOps strategy must support multiple clusters with different enforcement modes. How do you design the repository and operator configuration to avoid drift and misapplication?