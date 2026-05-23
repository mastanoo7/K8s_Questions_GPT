# Argo CD Questions

1. Argo CD syncs a production application but the deployment fails because the target namespace does not exist. How do you fix the application manifest and recover the sync without manual edits in the cluster?
2. A production Argo CD project is configured with automated sync, but a custom resource is not applied due to a missing RBAC policy. How do you correct the access rules and ensure a safe sync path?
3. Argo CD reports a resource as out-of-sync even though the manifest appears unchanged. How do you determine whether the discrepancy is caused by generated fields, live state drift, or Argo CD server settings?
4. A large-scale Argo CD instance hits rate limits while syncing hundreds of apps. What architectural changes do you make to improve sync performance and reduce API pressure?
5. An Argo CD rollback is needed after a failed production release, but the previous revision was pruned. How do you recover the desired state and prevent similar rollback gaps?
6. A security audit flags Argo CD and the repo has too many direct write permissions. How do you harden Argo CD access and align it with enterprise least-privilege practices?
7. A production outage occurs because Argo CD cannot reconcile changes due to a corrupted repository cache. How do you recover the app state and repair the cache safely?
8. A multi-cluster Argo CD setup is not syncing one cluster because the cluster secret was rotated. How do you re-establish trust and verify the cluster connection without impacting other apps?
9. Argo CD is applying manifests with deprecated API versions and failing on newer clusters. How do you detect and remediate deprecated resources while preserving deployment history?
10. A project sync policy allows manual overrides, and an accidental manual update slips into production. How do you detect and revert the override and tighten the project policy?
11. Argo CD is unable to reconcile Helm chart values because the values file contains a secret placeholder. How do you handle secrets securely and restore the sync pipeline?
12. A production app in Argo CD is stuck in an inconsistent state because of a pre-sync hook failure. How do you recover without losing the desired application state?
13. A new Argo CD version changes the way sync waves are handled and an app deployment fails. How do you understand the change and fix the app manifests for the new behavior?
14. A deployment pipeline relies on Argo CD to promote apps across environments but one promotion is skipped. How do you debug the promotion logic and prevent environment drift?
15. Argo CD notifications stop working because the SMTP server credential expired. How do you restore incident awareness and validate notification health?
16. The Argo CD app set is configured with multiple sources and one source drift causes the whole app to fail. How do you isolate the bad source and recover the rest of the app without breaking production?
17. A production cluster with Argo CD experiences inconsistent sync due to a misconfigured `Application` resource path. How do you correct the path and validate the recovery?
18. A service is deployed by Argo CD but the cluster shows a different image tag than expected. How do you trace the source of the image override and fix the application definition?
19. Argo CD is enforcing sync for a namespace that contains manually managed resources. How do you reconcile the operational boundaries and avoid conflict between automation and manual changes?
20. A compliance requirement requires Argo CD to store audit logs for one year. What operational changes do you make in Argo CD and the cluster to support this requirement?
21. Argo CD detects `Resource not found` for a CRD used by a production application. How do you order the resource creation and fix the app’s dependency chain?
22. A cluster fails Argo CD app sync because the service account used by Argo CD lost permissions. How do you debug the service account binding and restore reconciling capability?
23. Argo CD is configured to automatically prune resources and it removes a resource still needed by another tool. How do you align lifecycle ownership across automation systems?
24. A production Argo CD instance is operating in air-gapped mode and cannot access the public repo. How do you configure a secure mirror and keep sync working reliably?
25. Argo CD is being used for multi-cluster workload promotion and one cluster has stale manifests. How do you debug the cause and ensure consistent app promotion across clusters?