# CSI Questions

1. After a CSI driver update, PVCs start failing with `failed to provision volume` in production. How do you trace the failure across the controller and node plugin components and determine whether the issue is driver-level or backend-specific?
2. A cluster has thousands of dynamic PVCs and the CSI provisioner is timing out. What production investigation steps do you take for the CSI controller manager and storage backend response times?
3. A stateful service emergency occurs when volumes are stuck in `Terminating` due to lingering CSI finalizers. What safe recovery actions do you take without data loss?
4. A storage backend performs a failover and the CSI node plugin reports `NodePublishVolume` errors on surviving nodes. How do you coordinate the Kubernetes side with the backend failover to restore mounts quickly?
5. A CSI driver requires privileged host access and a security audit flags the risk. How do you balance the operational need with hardening and minimize the attack surface?
6. A production cluster is converting to CSI snapshots for backup, but restore tests fail due to incompatible snapshot class definitions. How do you validate snapshot semantics and recover backup capability?
7. A PVC mount error appears only on nodes with older Linux kernels. How do you determine whether the CSI plugin, node driver, or kernel compatibility is responsible?
8. A rollout of a CSI driver with separate controller and node DaemonSet results in mismatched versions. How do you restore compatibility and avoid further provision failures?
9. A large storage vendor warns that your CSI driver is not honoring topology constraints. How do you reconcile the CSI volume topology with Kubernetes scheduling and recover affected workloads?
10. An outage occurs when a CSI driver crashes periodically while processing volume attach requests. How do you use logs, csi-provisioner metrics, and Kubernetes events to debug the root cause?
11. A production load reveals `Permission denied` on volume mounts for a CSI-managed PVC. How do you inspect file system permissions, mount options, and driver configuration to restore access securely?
12. A migration to a new CSI driver requires reattaching existing volumes. What approach do you use to minimize disruption and validate the transition in production?
13. A container runtime update changes the mount propagation semantics and breaks CSI volume mounts. How do you identify the compatibility boundary and recover workloads?
14. A CSI driver in the cluster registers multiple topology segments incorrectly. How does that impact scheduling and what steps do you take to correct the volume topology?
15. A stateful workload is failing due to `NodeUnstageVolume` errors after node maintenance. What node-level and driver-level checks reveal why the volume cannot be detached cleanly?
16. A production incident shows that CSI driver leases are not being renewed. How do you debug the liveness and health checks for the CSI controller and node plugin?
17. A compliance requirement mandates CSI driver audit logging. What configuration changes do you implement, and how do you ensure the audit logs are available for incident investigation?
18. A cluster sees slow mount operations after enabling CSI volume expansion. How do you determine whether the latency is caused by Kubernetes lifecycle changes, the plugin, or the storage backend?
19. A CSI driver upgrade changes the `fsType` handling and breaks existing applications. How do you manage compatibility risks across volumes and workloads?
20. A critical workload is scheduled on nodes that lack the CSI node plugin. How do you detect the plugin deployment gap and recover pod scheduling for volume-backed workloads?
21. A production outage is triggered by a transient storage backend outage and CSI retries are overwhelming the cluster. How do you implement backoff and recovery policies to prevent cascade failures?
22. A node-level power event causes some CSI driver pods to restart and lose volume attach state. What recovery patterns do you apply for fast and safe mount restoration?
23. A CSI driver's mutating webhook is failing with `403` and preventing volume creation. How do you identify whether the webhook, RBAC, or driver registration is the root cause?
24. A large cluster must support encrypted CSI volumes with strict key management. What architecture and operational controls do you use to ensure secure volume provisioning?
25. A production environment faces `volume attachments not found` after a cloud provider region outage. How do you recover the volume attachments and prevent similar issues in multi-region CSI usage?