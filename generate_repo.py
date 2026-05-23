from pathlib import Path

base = Path('d:/K8s_Questions')
files = {
    'README.md': '''# Kubernetes Interview Question Repository

A professional collection of advanced, scenario-based interview questions for Senior Kubernetes Architects, Platform Engineers, Service Mesh Experts, DevOps, and SREs.

## Repository Overview

This repository is designed for enterprise-level interview preparation, focusing on real-world production incidents, reliability challenges, and operational troubleshooting across Kubernetes, Helm, Istio, service mesh, observability, GitOps, and multi-cluster environments.

## Folder Structure

- `kubernetes-core/`
- `kubernetes-networking/`
- `kubernetes-storage/`
- `kubernetes-security/`
- `kubernetes-observability/`
- `kubernetes-troubleshooting/`
- `kubernetes-scaling/`
- `kubernetes-upgrades/`
- `kubernetes-disaster-recovery/`
- `kubernetes-ha/`
- `kubernetes-performance/`
- `etcd/`
- `ingress/`
- `cni/`
- `csi/`
- `helm/`
- `helm-troubleshooting/`
- `helm-production-scenarios/`
- `istio/`
- `istio-traffic-management/`
- `istio-security/`
- `istio-troubleshooting/`
- `istio-observability/`
- `service-mesh/`
- `envoy/`
- `gitops/`
- `argo-cd/`
- `fluxcd/`
- `prometheus/`
- `grafana/`
- `loki/`
- `tempo/`
- `opentelemetry/`
- `sre-scenarios/`
- `production-outages/`
- `migration-scenarios/`
- `cost-optimization/`
- `security-scenarios/`
- `hybrid-cloud/`
- `multi-cluster/`

## Services Covered

- Kubernetes Core components: `etcd`, `kube-apiserver`, `kubelet`, `scheduler`, `controller-manager`
- Networking and CNI: `CoreDNS`, `Ingress`, `NGINX`, `CNI` plugins
- Storage and CSI: `CSI`, `PersistentVolumes`, `StatefulSets`
- Platform tooling: `Helm`, `ArgoCD`, `FluxCD`, `GitOps`
- Service mesh and proxies: `Istio`, `Envoy`, `Service Mesh`
- Observability: `Prometheus`, `Grafana`, `Loki`, `Tempo`, `OpenTelemetry`
- Security: `RBAC`, `NetworkPolicy`, `Pod Security`, `OPA/Gatekeeper`
- Enterprise operational patterns: HA, DR, multi-cluster, hybrid cloud, cost optimization

## Interview Preparation Guidance

1. Review scenario-based questions across multiple categories.
2. Focus on production outages, root cause analysis, and post-incident actions.
3. Practice explaining architecture tradeoffs and operational mitigation strategies.
4. Prepare examples of your own experience with large-scale Kubernetes clusters.

## Difficulty Levels

- Advanced: senior professionals with 5–15 years of production experience.
- Enterprise: questions assume multi-region, multi-cluster, high-traffic, compliance, and resilience constraints.
- Troubleshooting-oriented: questions revolve around real incident diagnosis and recovery.

## Categories of Questions

- Kubernetes Core and control plane incidents
- Networking and service discovery failures
- Storage and stateful production recovery
- Security, compliance, and policy enforcement
- Observability gaps and monitoring bottlenecks
- Helm deployments and GitOps drift
- Istio and service mesh traffic management
- Multi-cluster and hybrid cloud reliability

## Enterprise Interview Expectations

- Describe the incident timeline and operational controls.
- Identify the likely root cause and evidence required.
- Explain the impact of changes on availability, performance, and security.
- Assess tradeoffs between speed, correctness, and risk.
- Use concrete metrics, alerts, and cluster health signals where possible.
''',
    'kubernetes-core/README.md': '''# Kubernetes Core Questions

1. In a production cluster with 2000 nodes and 15,000 pods, the API server begins returning 500 errors sporadically after a rolling upgrade of control plane nodes. What is your approach to identify whether the failure is due to etcd latency, API apiserver thread exhaustion, admission controller timeouts, or scheduler queue pressure?
2. Your cluster has experienced repeated `kubectl get pods` hangs from CI pipelines while node metrics show no CPU or memory saturation on control plane nodes. What diagnostic steps do you take and which logs or metrics are most critical?
3. During a high traffic event, the scheduler suddenly stops binding pods and emits `FailedScheduling` with unusual errors. How do you determine whether the issue originated from the scheduler cache, API watch delivery, or a misbehaving custom scheduler extender?
4. A production cluster reports `NodeNotReady` on several nodes after a kernel patch was applied to the worker pool. Describe how you would verify kubelet health, container runtime connectivity, and node-level resource pressure while maintaining cluster availability.
5. You observe persistent `CrashLoopBackOff` on a scheduler metrics exporter pod after a controller-manager upgrade. What are the possible causes and how do you isolate a bug in the metrics exporter versus a control plane resource regression?
6. A control plane rollout requires zero downtime for API availability, but a certificate rotation causes `Unauthorized` responses in a subset of clients. How do you manage the rollout and rollback process to maintain trust and connectivity?
7. In a high-security enterprise environment, the control plane is configured with an external admission webhook that intermittently refuses requests during peak load. How would you debug the webhook failure modes and protect API availability under these constraints?
8. The etcd cluster reports `leader changed` messages at a high frequency after control plane scaling. What are the operational risks and how do you validate whether the underlying cause is network partition, resource exhaustion, or etcd version mismatch?
9. An audit finds that several control plane components are using hostPath volumes for temporary storage on managed control plane nodes. What concerns arise and how would you redesign the architecture to meet enterprise compliance and HA requirements?
10. A production change to the scheduler profile triggers pods to remain Pending with `Insufficient resources` even though cluster capacity is available. How do you assess scheduler predicates, taints/tolerations, and resource affinity rules in this scenario?
11. Your cluster is configured with `NodeLease` but nodes are still flapping NotReady after API timeouts. How would you evaluate kubelet heartbeats, API server load, and lease renewal behavior under sustained load?
12. A misconfigured PodPriority profile causes high importance workload eviction during an outage. How do you determine the correct priority order and recover the critical services without destabilizing the cluster?
13. You find stale finalizers preventing deletion of dozens of production namespaces after a failed operator installation. What is your operational process for safely cleaning cluster-level resources and preventing similar incidents?
14. After a controller-manager crash, the number of orphaned resources increases. What evidence do you collect to confirm whether the crash caused reconciliation delays, resource thrashing, or data inconsistency?
15. A cluster running multi-tenant workloads observes CPU throttling only on the kube-proxy daemonset pods. How do you determine whether the issue is due to node-level CPU pressure, iptables reconciling, or a CNI incompatibility?
16. A security audit demands a hardened control plane with restricted outbound access. What production failure modes must you anticipate for kubelet, scheduler, and controller-manager communication, and how do you validate the hardened architecture?
17. A managed Kubernetes control plane upgrade fails at the final stage with `Unable to update control plane endpoints`. What on-premises and cloud-specific issues do you investigate first, and how would you recover the cluster?
18. A production incident shows API server latency spikes correlated with frequent `kubectl proxy` connections from a monitoring tool. How do you isolate the client load from genuine cluster load and remediate without disabling the service?
19. After autoscaling the control plane, etcd metrics reveal large disk stalls on the leader. What is your diagnosis path for control plane disk I/O, compaction policy, and cluster topology changes?
20. You are asked to design an enterprise fallback when the primary Kubernetes API becomes unavailable during blackouts. What mechanisms and DR options do you propose while avoiding split-brain and data loss?
21. A CDC pipeline on the cluster writes directly to etcd endpoints during an outage. How do you secure control plane access and prevent unauthorized writes while preserving necessary read-only telemetry?
22. An operator configures `EndpointSlices` with custom topology hints that cause shard misplacement. How do you debug this in the control plane and understand the impact on scheduler decisions and service discovery?
23. A newly deployed admission plugin is causing API server request latencies to exceed SLOs. What tools and metrics do you use to triage plugin performance versus API server backend load?
24. A production cluster is using self-hosted control plane components and experiences a kube-apiserver DNS issue during bootstrap. What are the relevant bootstrapping and endpoint discovery failure points you would investigate?
25. Your enterprise deployment uses pod anti-affinity for control plane addons, but a node outage still causes cascading failures. How do you review the antifinity rules, pod topology spread, and failure domains to reduce blast radius?
''',
    'kubernetes-networking/README.md': '''# Kubernetes Networking Questions

1. In a global ecommerce cluster, CoreDNS begins returning `SERVFAIL` for internal service names during peak traffic. How do you pinpoint whether the failure is caused by upstream DNS overload, cache exhaustion, or a misconfigured stub domain?
2. A production network outage causes all ingress traffic to fail for a subset of namespaces while internal pod-to-pod communication remains healthy. Which networking components do you inspect first and how do you distinguish CNI path issues from ingress controller failures?
3. A multi-AZ cluster experiences `Connection refused` from services behind a `LoadBalancer` type service after a rolling CNI plugin upgrade. What diagnostics do you run for iptables, routes, and node port connectivity?
4. The NGINX ingress controller starts dropping TLS connections with `502` errors after a certificate renewal. How do you verify the certificate chain, SNI configuration, and upstream service health in a production environment?
5. During a traffic surge, a critical service is intermittently unreachable and the Pod logs show only `503 Service Unavailable`. How do you evaluate ingress rules, backend readiness gates, and service endpoint churn?
6. A phased rollout of network policies causes some tenants to lose access to shared logging services. What steps do you take to debug policy evaluation order, default deny behavior, and cross-namespace communication in production?
7. You inherit a cluster where CNI IPAM is oversubscribing address pools and node podCIDR space is exhausted. How do you plan the remediation without causing service disruption or significant pod eviction?
8. A service mesh ingress gateway begins to exceed connection limits and drop requests. How do you investigate Envoy listener exhaustion, upstream cluster configuration, and potential DDoS protection misconfiguration?
9. A core service responds slowly after enabling HTTP/2 on the ingress. How do you isolate whether the issue is ingress config, backend app, or client-side connection reuse under enterprise load?
10. Your cluster uses hostPort for legacy services, and node network isolation starts failing after applying a new Calico policy. How do you reconcile hostPort behavior with policy enforcement and node-local traffic needs?
11. A production cluster shows widespread `kube-proxy` sync failures with `RouteLocalnet` errors. What underlying host network conditions, kernel module issues, or CNI integration problems do you inspect?
12. In a multi-cluster gateway deployment, some clients intermittently hit stale DNS records. How do you debug DNS propagation versus service mesh gateway routing and ensure consistent global traffic distribution?
13. A security incident reveals that a public service's NodePort is still reachable despite a firewall rule change. How do you audit service exposure, network policy coverage, and cloud provider load balancer settings?
14. A cluster upgrade causes CoreDNS pods to restart due to memory OOMs. How do you determine whether the root cause is resource limit misconfiguration, high query cardinality, or a malformed external zone?
15. A production outage results from a `DaemonSet` CNI plugin failing to roll out on new nodes. How do you handle the partial network bootstrap problem and bring the cluster back to a consistent state?
16. A custom ingress class is deployed to support weighted traffic splitting. The application now fails on certain routes. How do you validate the ingress class implementation, annotation parsing, and backend service selection?
17. A major internal service reports `503` errors only for clients that resolve through a VPN. How do you verify network overlay paths, service CIDR accessibility, and CNI routing rules across the VPN boundary?
18. You discover that `NetworkPolicy` rules were applied with the wrong `podSelector`, blocking health probes. How do you safely test and apply the corrected policy in a live production cluster?
19. A service mesh deployment is experiencing high latency due to Envoy sidecar DNS retries. How do you isolate the root cause between application DNS usage, mesh service discovery, and upstream cluster endpoint health?
20. A production ingress controller host loses its `tls-cert` secret. What steps do you take to restore secure traffic and validate that no sessions are being served with expired credentials?
21. During a blue-green promotion, you see 100% of traffic routed to the old version despite updated ingress weights. How do you debug the deployment path from ingress definition to backend cluster and rollback safely?
22. A CSP compliance audit flags external DNS lookups from internal pods. How do you identify the responsible workloads and implement a production-safe DNS policy?
23. A large enterprise cluster uses dual-stack networking and starts losing IPv6 connectivity after a node patch. What production checks do you perform to validate dual-stack CNI compatibility and service allocation?
24. You are investigating an outage where `/etc/resolv.conf` on several pods contains stale cluster DNS addresses. Which kubelet and pod lifecycle events do you analyze to determine the cause?
25. A production outage is triggered by a failed `PodDisruptionBudget` during network maintenance. How do you balance network upgrades with maintaining service availability?''',
    'kubernetes-storage/README.md': '''# Kubernetes Storage Questions

1. A StatefulSet serving a transactional database enters an unhealthy state due to repeated PVC binding failures after a storage class change. How do you debug the CSI driver logs, PV provisioning path, and storage backend quotas in a production environment?
2. During a disaster recovery test, persistent volumes fail to attach on restored worker nodes. What cluster and storage subsystem signals do you inspect to distinguish kubelet attach/detach problems from backend storage availability issues?
3. A production application experiences `OOMKilled` containers after storage performance throttling delays readiness probes. What is the root-cause hypothesis and which storage monitoring metrics are essential?
4. Your cluster uses delayed volume expansion and a hotpatch breaks the `ResizeController`. How do you recover from the resulting stuck PVCs while maintaining data consistency for stateful workloads?
5. A major outage is traced to a CSI driver crash loop on the storage control plane nodes. How do you approach diagnosing the controller and node plugin components in a distributed CSI deployment?
6. A storage vendor reports intermittent `UNAVAILABLE` responses from the backend array causing PV mount failures. How do you isolate the Kubernetes attach/mount lifecycle from the backend storage health and driver compatibility?
7. A compliance audit requires encrypted PVs, but your existing storage class does not support encryption in transit. What production migration strategy do you recommend for moving stateful workloads with minimal downtime?
8. A production cluster sees PVC bound but pods remain in `Pending` with `AttachVolume` errors. Which Kubernetes and CSI events point to a node registration problem versus storage backend access denial?
9. A PostgreSQL StatefulSet loses quorum after a node reboot and remaining replicas fail to mount volumes. How do you recover the database and ensure the storage layer remains consistent across the StatefulSet?
10. The cluster autoscaler adds nodes but stateful workload pods are not rescheduled because PVs are stuck in `Terminating`. How do you detect and resolve the underlying finalizer or attachment issue?
11. A production job writes tens of thousands of files and the storage backend exceeds IOPS limits, causing application errors. What tuning and architecture changes do you propose at the volume and workload level?
12. A PVC is accidentally deleted in production, and the underlying PV is retained. What recovery steps do you take on the Kubernetes side, and how do you verify that data is restored correctly?
13. A storage class misconfiguration causes volumes to provision with the wrong capacity. How do you correct the issue for a live enterprise workload without triggering a disruptive storage migration?
14. You see persistent `FileSystemResizePending` warnings on a class of PVCs after changing the storage backend. What failure modes do you consider for the node filesystem resize versus volume expansion workflow?
15. A CSI driver upgrade across hundreds of nodes is failing due to version skew between controller and node plugin. How do you roll back or coordinate the upgrade while avoiding pod eviction storms?
16. A production database cluster cannot recover after a Kubernetes version bump because the new kubelet has stricter `volumeMounts` validation. How do you identify and remediate the manifests and storage configuration that now fail validation?
17. A migration from block storage to file storage causes a StatefulSet to fail mount validation checks. How do you plan the cutover and troubleshoot the mount path differences in production?
18. A storage incident begins with `MountVolume.SetUp failed for volume` and `device not found`. Which sequence of kubelet, CSI, and node-level checks do you perform first?
19. A service outage is caused by high volume metadata latency on a cloud storage backend. How do you correlate storage backend performance to Kubernetes pod scheduling decisions and application SLO breaches?
20. A stateful workload requires cross-zone persistent storage and the cluster is experiencing storage topology mismatch. How do you validate volume topology, node affinity, and scheduler constraints to restore correct placement?
21. A production cluster is using `Retain` reclaim policy, but orphaned PVs accumulate. What operational controls do you implement to prevent storage leaks and maintain compliance?
22. An operator deploys volume snapshots for backup and the snapshot classes are not compatible with the current CSI driver. How do you recover snapshot-based restore capability and validate backup integrity?
23. A large application uses local persistent volumes for latency-sensitive data. After a node failure, pods cannot reschedule because the local volume references are lost. What high-availability patterns do you recommend for such workloads?
24. The cluster experiences `ReadOnlyFileSystem` errors on PVCs after a failed storage backend failover. How do you determine whether the failure occurred in the volume attach path or in the underlying storage replication?
25. In a production migration, you need to move from dynamic provisioning to static PVs without downtime. What steps do you take to preserve PVC bindings and avoid inconsistent volume claims?''',
    'kubernetes-security/README.md': '''# Kubernetes Security Questions

1. A financial services cluster reports unauthorized access to a privileged namespace via a leaked service account token. How do you investigate the scope, revoke access, and prevent future cross-namespace token exposure?
2. Your enterprise cluster must comply with Pod Security Standards while running legacy workloads. How do you design an incremental hardening plan that avoids production outages and identifies the highest-risk violations?
3. An operator upgrade introduces an admission controller that blocks ConfigMap creation for a critical service. How do you establish whether the failure is due to policy conflict, RBAC restriction, or webhook flakiness?
4. A runtime security alert indicates a pod attempted to access `/var/run/docker.sock` in production. What remediation and platform-level controls do you enact to protect node-level boundaries?
5. A service account used by CI/CD loses access to the kube-apiserver after a cluster migration. How do you diagnose token mounting, projected token expiration, and RBAC role binding changes in a live environment?
6. Your security team discovers that namespace labels are being spoofed to bypass network policy isolation. How do you validate label immutability and enforce strong tenant boundaries?
7. A production rollout of OPA/Gatekeeper policies causes several deployments to fail validation. How do you debug the rejected resources and safely adjust policies without opening a security gap?
8. A compliance audit requires all egress traffic from certain namespaces to be audited and blocked by default. How do you implement this in Kubernetes and how do you handle existing traffic flows during the rollout?
9. A node-level breach is suspected because a daemonset created a hostPath volume to write secrets. What security and operational actions do you take to contain the incident and remove the unauthorized workload?
10. An administrator reports `Forbidden` errors when accessing the cluster API after RBAC roles were updated. How do you distinguish between role binding propagation, aggregated roles, and stale cache issues?
11. A production outage occurs because a namespace-wide network policy accidentally blocked readiness probe traffic. How do you correct the policy and prevent similar probe failures in future deployments?
12. A service mesh mTLS rollout in production fails because sidecars cannot establish own trust to root certificates. Which debug signals do you use for Istio control plane and workload sidecars?
13. A high-risk workload requires strict file-system restrictions but the underlying container runtime does not support the desired pod security profile. What platform design changes do you recommend to preserve the security posture?
14. A cloud provider rotates API credentials and the cluster lost access to external secret stores. How do you recover external secret retrieval and validate that service accounts and RBAC are still valid?
15. A new admission webhook is denying pod creation due to a missing annotation in legacy manifests. How do you reconcile the webhook policy, manifest drift, and emergency exemptions in production?
16. Your cluster uses projected service account tokens and one namespace experiences frequent `401 Unauthorized` failures. What production issue is most likely and how do you verify the token audience, expiration, and automated refresh behavior?
17. A privileged daemonset takes ownership of a host network interface and triggers a security review. How do you assess whether the workload can be hardened or should be replaced to reduce attack surface?
18. A security incident reveals secrets mounted in plain text to application pods. How do you design a mitigation plan that includes secret encryption, scoped access, and runtime detection for production workloads?
19. A multi-tenant cluster is required to enforce FIPS compliance at the node and pod levels. What operational tradeoffs do you expect and how do you validate that FIPS restrictions do not break critical workloads?
20. A network policy audit discovers that a default deny rule was missing from several namespaces. What is your remediation sequence and how do you enforce consistent policy guardrails across teams?
21. A production environment has inconsistent Pod Security Admission enforcement across cluster regions. How do you reconcile enforcement mode, policy versions, and rollback criteria for a global rollout?
22. A service mesh security incident involves mutual TLS between gateways and workloads failing only in one region. Which configuration, certificate, and trust chain checks do you perform?
23. A critical discovery shows that certain `ClusterRole` permissions are overly broad for a shared platform operator. How do you safely refactor these roles without causing control plane or operator disruptions?
24. A PCI audit requires all Kubernetes API audit events to be retained for 365 days. How do you design the audit pipeline and handle storage, performance, and log integrity constraints?
25. A production cluster is configured with `HostPath` volumes for shared data and security must be strengthened. What alternative architecture do you propose and why is the current model problematic?''',
    'kubernetes-observability/README.md': '''# Kubernetes Observability Questions

1. A production outage began with missing alerts for a critical service because the Prometheus scrape config was not updated after a pod label change. How would you investigate the alert gap and ensure future config drift is detected?
2. Your observability team receives a report that request traces are missing for a service using OpenTelemetry. What production-level causes do you consider for instrumentation, collector pipeline drops, or backend ingestion throttling?
3. During a scaling event, Prometheus query latency spikes and dashboards become unusable. What tuning and sharding strategies do you apply while preserving infection-free alerting coverage?
4. A Grafana deployment is unable to render dashboards because Loki ingestion latency exceeds thresholds. How do you debug the pipeline from log producers to queries in a production cluster?
5. A distributed tracing pipeline shows missing spans only for cross-cluster calls. How do you validate service mesh propagation, sampling configuration, and exporter connectivity in a multi-cluster setup?
6. The cluster experiences false positives in `kube_pod_container_status_restarts_total` alerts because jobs are generating frequent restarts. How do you tune alert thresholds and differentiate critical failures from expected batch behavior?
7. Your team discovers an observability gap where audit logs from one region are not present in the central logging stack. What are the likely causes and how do you restore missing compliance data?
8. A production query in Prometheus returns partial data due to high cardinality of a service label. How do you identify the problematic labels and reduce cardinality without losing essential metrics?
9. A Loki cluster starts rejecting ingestion because it hit the maximum index size. What operational controls and retention policies do you implement to recover stability?
10. An enterprise service dashboard goes blank after a Grafana upgrade. What troubleshooting steps do you take to recover dashboards and verify backend compatibility with data sources?
11. Your observability platform is missing pod-level metrics after a kubelet version upgrade. How do you determine whether the issue is due to exporter changes, cAdvisor metrics API changes, or kubelet config drift?
12. An SLO breach occurred because alerting was suppressed by a maintenance window during a genuine outage. How do you improve incident detection and reduce manual suppression risk?
13. A production service is not generating traces because the OpenTelemetry collector is dropping batches during memory pressure. How do you adjust pipeline buffering, resource limits, and backpressure handling?
14. A compliance incident reveals that access to observability dashboards is not audited. What changes do you make to Grafana and Prometheus to satisfy enterprise audit requirements?
15. An application team reports that logs from one namespace have disappeared from Loki after a retention configuration change. How do you restore the missing logs and identify the configuration gap?
16. A multi-tenant observability stack is overloaded with metrics from developer namespaces. How do you enforce team-level governance, metric relabeling, and ingestion controls to contain cardinality growth?
17. Your cluster has an alerting rule that triggers on `kube_apiserver_request_duration_seconds` but ignores backend `503` spikes. How do you redesign the rule to capture real outage symptoms?
18. A production incident reveals that Prometheus service discovery is missing endpoints for a stateful workload. What service and endpoint conditions do you inspect to fix the scrape target issue?
19. A workload’s logs are missing from Loki because the sidecar cannot access the host filesystem. How do you validate the sidecar configuration, volume mounts, and node security restrictions?
20. A Grafana instance is failing to send notifications due to SMTP credential expiration. How do you recover notification delivery while ensuring incident response remains intact?
21. Your organization needs end-to-end observability for a hybrid cloud deployment. What architecture tradeoffs do you evaluate for data collection, storage locality, and network cost?
22. A production regression causes `tempo_span_count` to drop unexpectedly. How do you determine whether the tracing service itself is failing or the instrumentation is no longer emitting spans?
23. A distributed tracing pipeline shows huge latency between the collector and backend. What performance bottleneck do you investigate and how do you ensure production tracing remains reliable?
24. A security review requires redacted sensitive fields in logging pipelines. How do you implement this in Loki/OpenTelemetry while preserving debugging value and avoiding data loss?
25. A large-scale cluster experiences intermittent observability outages during peak traffic. How do you design a more resilient monitoring stack with backup scrape targets and failover alerting?''',
    'kubernetes-troubleshooting/README.md': '''# Kubernetes Troubleshooting Questions

1. A production cluster reports `CrashLoopBackOff` on 50 application pods after a network policy change. How do you approach triage of the pod lifecycle, startup probes, and network connectivity in a live incident?
2. A cloud provider notifies you of `OOMKilled` worker nodes in a managed node pool. How do you determine whether the source is a runaway container, kubelet eviction threshold, or benign burst workload?
3. A `kubelet` on a critical node enters `Unknown` state and stops updating pod status. What evidence do you collect from systemd, kubelet logs, and node leases to understand the failure mode?
4. During a deployment, a key service enters `Pending` because of a mysterious `Insufficient memory` error despite available node capacity. What investigation path do you use to uncover reserved resources, DaemonSet overhead, or scheduler miscalculation?
5. A production outager reveals `Init` containers are failing after an image registry change. How do you evaluate image pull secrets, registry TLS trust, and container runtime connectivity in real time?
6. A large-scale cluster shows `NodePressure` events only on older hardware in one region. What metrics and node conditions help you decide whether to retire the hardware or tune node allocatable resources?
7. A stateful workload is stuck in `Terminating` because of a `Finalizer` on a PVC. What safe procedures do you follow to unblock the workload and preserve data integrity?
8. A cluster experiences frequent `kube-apiserver` failovers with no obvious error logs. What control plane signals, HA proxy behavior, and network path issues do you inspect to isolate the root cause?
9. A multi-tenant workload observes port conflict errors from `hostPort` services after a platform upgrade. How do you debug the collision and what platform rule changes are appropriate?
10. A `CrashLoopBackOff` incident is caused by an application container starting successfully but failing liveness probes after 15 seconds. How do you distinguish application startup slowness from probe config issues under load?
11. A Kubernetes cluster operator detects kubelet certificate expiration in production. How do you perform the rotation safely and ensure no worker nodes become unregistered during the process?
12. A deployment rollback is blocked by stuck replica sets and orphaned pods. What steps do you take to restore a stable application state and verify the rollback action completed successfully?
13. A `kubectl describe` reveals `Back-off restarting failed container` on a pod with no recent manifest changes. How do you establish whether the underlying cause is image corruption, volume mount errors, or runtime environment drift?
14. A production cluster is failing to schedule pods because the API server returns `too many requests` during admission. What rate-limiting and webhook strategies do you apply to recover admission throughput.
15. A customer-facing service is marked unhealthy by the load balancer while pods are `Running`. What layered checks do you perform on readiness probes, service endpoints, and ingress health checks?
16. A kube-apiserver audit reveals mismatched object versions across caches after a control plane failover. What troubleshooting path do you take to validate etcd consistency and API watch delivery?
17. A Kubernetes deployment uses `hostPath` volumes and a config change causes file permission failures in production. How do you troubleshoot the pod mount lifecycle and restore correct permissions without redeploying all workloads?
18. A cluster experiences intermittent `NodeNotReady` messages during a rolling application rollout. How do you determine whether the root cause is workload resource usage, underlying kernel issues, or node maintenance events?
19. A service logs show repeated `connection reset by peer` from Istio sidecars after a platform network policy change. How do you isolate whether the issue is in pod networking, sidecar proxy, or the upstream service?
20. A memory leak in a control plane component leads to `OOMKilled` on the kube-controller-manager. What recovery and post-mortem analysis do you perform in a production environment?
21. A production incident is traced to a stale endpoint on a headless service. How do you verify endpoint controller reconciliation and service selection behavior under enterprise load?
22. A node reboot sequence leaves some pods in `ContainerCreating` for an extended period. Which kubelet and container runtime checks reveal why volume mounts or network setup are blocked?
23. A critical stateful application cannot recover from a previous outage because PVCs remain in `Lost` state. What troubleshooting steps help you recover storage attachments and re-establish the StatefulSet?
24. A cluster scale-up event reveals `Insufficient cpu` errors even though new nodes were added. What scheduler and resource allocation insights help you fix the mismatch between cluster capacity and actual scheduling decisions?
25. A production monitoring alert triggers for `kube_pod_container_status_waiting_reason` on many pods. How do you prioritize which waiting reason, node, or namespace to troubleshoot first?''',
    'kubernetes-scaling/README.md': '''# Kubernetes Scaling Questions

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
25. Your enterprise platform requires a capacity planning process for Kubernetes growth. What real operational data and failure scenarios do you use to model future scaling demand?''',
    'kubernetes-upgrades/README.md': '''# Kubernetes Upgrades Questions

1. During a major version upgrade, the cluster control plane becomes unavailable for several minutes. How do you qualify whether the outage was caused by API server restart sequencing, etcd compatibility, or admission webhook regressions?
2. A production cluster upgrade fails in the middle of the process and leaves some nodes at a mixed control plane version. What recovery procedure do you follow to restore a consistent and supported cluster state?
3. An application deployment fails after a kubelet upgrade due to stricter validation of `emptyDir` mount paths. How do you identify the exact manifest incompatibility and implement a safe rollback or fix?
4. Your organization must perform a zero-downtime upgrade for a global cluster. What canary and validation strategies do you use to ensure the first control plane nodes are healthy before scaling the rest?
5. A managed Kubernetes upgrade triggers an etcd snapshot restore because the cluster loses quorum. What operational controls do you put in place to avoid quorum failure and accelerate recovery?
6. A production upgrade is blocked because custom CRDs are not recognized by the new API version. How do you handle the CRD conversion, validation, and compatibility testing in an enterprise rollout?
7. A security patch upgrade requires immediate action, but the cluster is already under heavy load. How do you prioritize the patch against stability and what migration path reduces risk?
8. A blue/green upgrade of a control plane component reveals that the old and new versions have different admission behavior. How do you diagnose and reconcile the mismatch in production without service interruption?
9. A node pool upgrade causes many pods to enter `ImagePullBackOff` due to changes in node image pull secrets. How do you resolve the issue and prevent it from recurring in future upgrades?
10. A rolling upgrade of a large cluster begins to show `ImagePullBackOff` on legacy workloads because the new nodes have stricter registry TLS settings. What compatibility checks are necessary before upgrading all node pools?
11. The cluster upgrade plan includes an etcd version bump and the new version introduces stricter quorum enforcement. What pre-upgrade tests do you run for asymmetric node maintenance and partition tolerance?
12. An enterprise audit requires documenting the upgrade rollback plan for all production Kubernetes versions. What elements must the rollback plan include and how do you ensure it is executable under incident conditions?
13. A production upgrade path is complicated by multiple API deprecations in workload manifests. How do you create a remediation plan that captures both application and cluster manifest changes?
14. A managed control plane upgrade results in failing webhook calls due to a missing TLS bundle. How do you restore API access and validate webhook trust during the upgrade window?
15. A node upgrade operation is causing sudden `NodeNotReady` across a subset of workloads because of incompatible kube-proxy host networking. How do you isolate the issue and roll back the affected nodes?
16. A cluster upgrade fails after kubelet certificates expire mid-flight. How do you safely rotate certificates and resume the upgrade without leaving nodes unmanaged?
17. Your team wants to adopt continuous upgrade practices for Kubernetes minor versions. What operational guardrails and rollback mechanisms must be in place to avoid incremental production instability?
18. A production cluster upgrade reveals a new feature gate that changes scheduler behavior. How do you decide whether to enable the gate immediately or defer it until after the upgrade?
19. A cloud provider upgrade schedule forces your cluster to perform a node image update. How do you decouple the cloud provider changes from your own application compatibility testing?
20. During an upgrade, you observe degraded control plane API performance despite all components appearing healthy. Which metrics and request traces can reveal hidden compatibility issues?
21. A patch upgrade is applied to a high-availability cluster and one of three control plane replicas fails with a persistent `CrashLoopBackOff`. What steps do you take to match the failure with the replica's environment and configuration?
22. A cluster upgrade to a new Kubernetes major version is blocked by an operator that does not support the target version. How do you mitigate the blocker and proceed with the upgrade roadmap?
23. A production environment must support skewed versioned components for several months. What documentation and operational controls are required for supporting a partially upgraded cluster?
24. An upgrade incident shows that a new `PodSecurityPolicy` equivalent is enforcing a policy the old version did not. How do you verify which workloads are impacted and keep the cluster functional during the transition?
25. Your team is preparing for a Kubernetes upgrade and needs to validate ETCD snapshot restore in advance. What recovery scenarios do you test and what criteria determine whether the cluster is ready to upgrade?''',
    'kubernetes-disaster-recovery/README.md': '''# Kubernetes Disaster Recovery Questions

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
22. A disaster scenario involves rotating the entire cluster while preserving active session state. What architectural patterns support this level of seamless recovery?''',
    'kubernetes-ha/README.md': '''# Kubernetes High Availability Questions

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
25. A global enterprise platform requires HA for both data plane and control plane across regions. What coordinated monitoring and recovery processes support that operational requirement?''',
    'kubernetes-performance/README.md': '''# Kubernetes Performance Questions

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
25. A platform incident reveals that cluster autoscaler decisions are causing performance regressions because nodes are destroyed too quickly. How do you optimize the node lifecycle for stable workload performance?''',
    'etcd/README.md': '''# etcd Questions

1. A production etcd cluster becomes unhealthy after adding a new member. What evidence do you collect to determine whether the failure is caused by incorrect peer URLs, clock skew, or network partition?
2. During a live incident, etcd reports `leader changed` frequently and API latency spikes. How do you assess whether the root cause is write contention, disk stalls, or a misconfigured heartbeat interval?
3. An etcd leader is lost after a storage volume fails on the primary node. How do you recover quorum safely and what checks ensure you avoid introducing a split-brain?
4. Your enterprise etcd cluster is running with regular snapshots, but restore tests show corrupted state. How do you validate snapshot integrity and improve your backup pipeline?
5. A node restart triggers an etcd member to be removed from quorum and not rejoin. How do you recover the node and remediate the membership state without data loss?
6. An etcd compaction backlog causes sustained disk I/O pressure under production write load. How do you tune retention, compaction, and snapshot settings for stability?
7. A cluster upgrade requires changing etcd TLS certificates while preserving cluster availability. What procedure do you follow to rotate the certificates and verify trust between members?
8. Your etcd metrics show high `etcd_server_proposals_failed_total` after a control plane workload surge. What are the likely causes and how do you resolve them?
9. A disaster recovery test reveals that your etcd cluster cannot restore because member IDs differ from the snapshot metadata. How do you reconcile the metadata and recover the cluster?
10. An etcd backup strategy uses `etcdctl snapshot save`, but restore time is too slow for business requirements. What changes do you propose for faster recovery and better RTO?
11. A production incident involves an etcd leader on a machine with a slow disk. How do you decide whether to promote a different leader, migrate the member, or replace the hardware?
12. A control plane audit reveals etcd data is not encrypted at rest on the storage layer. How do you address the compliance gap for enterprise deployments.
13. An etcd member is failing to authenticate due to expired client certificates. How do you rotate certificates and ensure the client-server trust chain is restored without impacting cluster operations?
14. Your etcd cluster is under-provisioned after adding many new namespaces and CRDs. Which capacity planning metrics do you monitor and how do you prevent future metadata growth issues?
15. A failed etcd migration leaves one member in a `unhealthy` state with mismatched WAL segments. How do you recover without losing committed data?
16. A production etcd cluster is exposed to a hostile network and begins receiving unexpected traffic. What security controls do you put in place to protect etcd and verify no unauthorized access occurred?
17. A large scale cluster experiences etcd quorum failure during a network outage. What recovery path do you use and what architecture changes mitigate similar future outages?
18. A control plane component is crashing due to stale etcd lease records. How do you diagnose lease expiry behavior and reconcile lingering locks or runtime state?
19. A backup restore exercise shows missing CRD data after etcd restore. How do you ensure all Kubernetes custom resources are preserved by your backup and restore workflow?
20. A production environment has different etcd TLS configurations in two regions. How do you validate cross-region trust and ensure consistent encryption settings across clusters?
21. A pod scheduling degradation is traced to etcd leader election flaps. What monitoring and alerting rules help you catch such problems before they impact applications?
22. A control plane failover event leaves etcd metrics lagging on a follower. How do you inspect replication state and restore healthy follower synchronization?
23. Your team needs to perform an etcd snapshot restore on an air-gapped cluster. What operational constraints do you expect and how do you prepare the restore media and cluster state?
24. An enterprise incident reveals etcd auto-compaction is disabled in production. What risks does that pose and how do you safely re-enable compaction without degrading performance?
25. A managed Kubernetes provider changes the etcd version compatibility guarantees. How do you approach validating whether your control plane and operators remain supported?''',
    'ingress/README.md': '''# Ingress Questions

1. A production ingress controller begins returning `503` during peak traffic after a TLS secret rotation. How do you verify the secret lifecycle, ingress reloads, and backend service readiness?
2. Your ingress controller is deployed in a high-availability pair but one pod fails readiness checks during normal traffic. How do you diagnose the root cause and preserve ingress availability?
3. A migration to a new ingress class causes half of the routes to fail with `404`. What debug process do you use to determine whether the issue is ingress class selector, service annotations, or path rewriting rules?
4. A backend service behind an ingress is healthy in the cluster but still returns `502`. How do you validate the upstream endpoints, service port mapping, and ingress controller configuration?
5. A certificate chain misconfiguration causes HTTPS traffic to fail only for certain browsers. How do you identify the incorrect certificate in the ingress chain and remediate it in production?
6. An ingress controller upgrade changes the default client body size and breaks file upload services. What steps do you take to restore functionality and make the change visible to platform teams?
7. Your production ingress is rate limited unexpectedly after a WAF rule update. How do you determine whether the issue is at the ingress controller, external firewall, or application layer?
8. A blue-green deployment uses two ingress resources, but traffic is still split unevenly. What validation checks do you perform on backend weights, service selectors, and ingress routing rules?
9. A legacy workload relies on `rewrite-target` annotations and fails after ingress controller policy hardening. How do you reconcile the policy with the legacy route behavior?
10. A DNS failover occurs while ingress controller endpoints are being updated. How do you ensure the new ingress endpoints become healthy quickly and avoid stale DNS caching?
11. An ingress health check uses a path that only exists on the old version of an application. How do you correct the health check configuration and prevent future rollout issues?
12. A production cluster with a custom ingress controller suffers from memory leaks and pod restarts. How do you trace the work queue, config reloads, and memory usage patterns in the controller?
13. A service mesh ingress gateway is layered behind a standard ingress controller and traffic is being dropped. How do you debug the service mesh and ingress controller interaction at the edge?
14. A managed ingress service is failing because the load balancer no longer reaches pod ports. How do you verify service type, cloud provider config, and node port exposure?
15. A restrictive network policy blocks ingress-to-pod traffic for new services. How do you identify the service endpoints and policy rules causing the outage?
16. A production issue occurs when an ingress annotation controlling timeouts is ignored. What causes can you investigate in the controller and ingress spec?
17. Your ingress controller is configured with multiple TLS certificates and one route begins failing after a wildcard cert change. How do you troubleshoot certificate selection and SNI behavior?
18. An ingress controller uses a custom error page and fails to display it during certain failures. What part of the request pipeline do you inspect to restore the custom error behavior?
19. A cluster experiences `IngressClass` drift and routes are routed to the wrong controller. How do you detect the drift and fix the class assignment in production manifests?
20. A production outage is traced to hostPort conflicts from ingress controller pods. How do you detect the conflict and choose a safer deployment pattern?
21. A configuration change in the ingress controller causes the `default-backend` to be unreachable. How do you validate the default backend behavior and restore proper 404 handling?
22. A service behind ingress loses session affinity after a rollout. What settings and debugging steps do you use to restore sticky sessions without compromising availability?
23. An ingress controller starts rejecting requests because its custom health probe endpoint returns 500. How do you determine whether the probe, application, or controller config is the source of failure?
24. A production ingress is configured with external authentication and the auth service is unavailable. How do you mitigate the failure while preserving security posture?
25. A compliance requirement demands HTTPS-only ingress and strict redirect policies. How do you audit and validate the ingress resources to ensure no insecure routes remain?''',
    'cni/README.md': '''# CNI Questions

1. After a CNI plugin upgrade, some pods can no longer communicate across nodes while same-node traffic is fine. How do you debug the CNI datapath and determine whether the issue is IPAM, routing, or overlay misconfiguration?
2. Your cluster uses BGP-based CNI routing and a route flap causes packet loss for service traffic. How do you isolate the Kubernetes CNI state from the underlying network fabric?
3. A node becomes `NotReady` and there are `cni failed to initialize` messages in kubelet logs. What are your first checks for CNI binary deployment, config map validity, and node-level permissions?
4. A production security policy requires encrypting pod-to-pod traffic at the network layer, but the CNI plugin is not supporting the mode. How do you evaluate alternatives and migrate safely?
5. The CNI plugin starts leaking IPs after a burst of pod churn. What tools and metrics do you use to diagnose IPAM exhaustion and stale allocation cleanup?
6. A custom CNI provider is deployed in production and drops packets between certain namespaces. How do you determine whether the problem is in the CNI plugin chains, policy enforcement, or service CIDR overlap?
7. A node reboot leaves the CNI state inconsistent and pods cannot be scheduled because the network namespace is stale. What recovery steps do you take on the node and how do you prevent recurrence?
8. A large cluster is migrated from one CNI plugin to another and some services become unreachable. What migration and rollback strategies do you apply to ensure network stability?
9. A cloud provider CNI add-on fails when the node bootstrap script updates `cni-bin-dir`. How do you recognize the resulting outage and recover the plugin deployment without disrupting running pods?
10. A misconfigured CNI MTU causes large payloads to fragment and drop on production traffic. How do you detect the MTU mismatch and correct the overlay configuration?
11. The platform team observes high CPU usage in the CNI daemonset pods during normal traffic. How do you pinpoint whether the issue is caused by CNI packet processing, host networking, or workload behavior?
12. A `NetworkPolicy` audit reveals unreachable traffic for the monitoring stack after CNI policy enforcement changes. How do you reconcile the enforcement with legitimate observability flows?
13. A node with privileged multi-tenant workloads starts failing to initialize the CNI plugin due to SELinux restrictions. What operational changes do you make to support the plugin securely?
14. A production cluster uses `hostPort` and `hostNetwork` with a CNI overlay, and some services sporadically fail. How do you verify the interaction between host networking and the overlay plugin?
15. A CNI plugin upgrade changes the default `podCIDR` allocation behavior. How do you ensure the new allocation strategy does not conflict with existing services and node address space?
16. A platform issue causes CNI config files to be accidentally deleted on a node. What node recovery and cluster validation steps help restore network connectivity without losing pod state?
17. A large-scale cluster has split `podCIDR` ranges between regions and experiences cross-cluster routing issues. How do you verify CIDR planning and correct CNI address allocation?
18. A production outage starts with DNS failures only on pods created after a rolling node maintenance. How do you determine if CNI initialization, kubelet DNS config, or CoreDNS service issues are the culprit?
19. A CNI plugin reports `unknown command` after a node image upgrade. What compatibility checks do you perform between the node OS, CNI binaries, and plugin manifests?
20. A security incident requires auditing all CNI binaries and network policies. How do you map the CNI supply chain and verify the deployed configuration for production compliance?
21. A cluster using IPv6 has CNI failures that only affect one node pool. How do you isolate the node-level configuration from cluster-wide CNI policy and routing rules?
22. A production cluster integrates service mesh sidecars, and a CNI issue prevents traffic interception. What debug signals show whether the mesh injection or the CNI path is at fault?
23. A pod startup failure is caused by the CNI plugin being unable to create the network namespace. What log sources and host state data do you examine to reconstruct the failure?
24. A node-level kernel upgrade changes the behavior of IP forwarding and breaks the CNI plugin. How do you diagnose and roll back or reconfigure the affected nodes?
25. A managed CNI provider changes its upstream configuration, and your cluster begins to drop UDP traffic. How do you validate whether the issue is due to CNI policy changes or application behavior?''',
    'csi/README.md': '''# CSI Questions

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
25. A production environment faces `volume attachments not found` after a cloud provider region outage. How do you recover the volume attachments and prevent similar issues in multi-region CSI usage?''',
    'helm/README.md': '''# Helm Questions

1. A production deployment using Helm fails with `release: not found` after a chart was deleted manually. How do you reconcile the Helm state with the cluster state and prevent drift?
2. During a large-scale release, a Helm upgrade stalls because hooks are waiting on a job that never completes. How do you troubleshoot the hook lifecycle and recover the deployment path?
3. Your enterprise Helm chart has conditional templates that render differently across namespaces. How do you validate the chart logic to ensure consistent production behavior?
4. A Helm rollback is needed after a config change causes cascading pod restarts. What evidence do you gather to decide whether rollback is the safest option versus patching the release in place?
5. A chart upgrade introduces a new `ClusterRole` and unexpectedly breaks RBAC rules. How do you validate Helm-generated RBAC resources and roll back the upgrade safely?
6. A production incident shows TLS secrets are not being rendered correctly by Helm values. What Helm templating and secrets handling issues do you investigate?
7. A Helm release upgrade is failing due to `cannot re-use a name` in a large enterprise cluster with tens of namespaces. How do you diagnose the release name collision and resolve the deployment conflict?
8. A new Helm release is deploying multiple interdependent charts and one dependency fails. How do you manage the failure, inspect chart dependency resolution, and restore the platform state?
9. Your Helm chart uses `post-renderer` hooks and the rendered manifests are failing validation in production. How do you debug the rendering pipeline and restore successful deployment?
10. A Helm chart upgrade introduces a new Service type and external traffic stops working. What manifest and cluster-level checks do you perform to restore the service while preserving the release history?
11. A production cluster has drift between Helm release state and actual cluster resources after a manual patch. How do you detect the drift and decide whether to reconcile or re-install the release?
12. A Helm release uses `atomic` upgrades but the rollback still leaves orphaned resources. How do you analyze the failure and improve your release lifecycle handling?
13. A chart uses complex `if` statements and `toYaml` conversion, causing invalid manifests in a prod rollout. How do you inspect the rendered output and correct the chart to avoid future incidents?
14. A security review requires Helm releases to avoid embedding secrets in values. What patterns do you adopt for secret management and how do you remediate existing releases?
15. A production platform has a Helm chart that creates `RoleBinding` in the wrong namespace. How do you detect and fix the chart scope issue without impacting other releases?
16. A cloud provider rate limit causes Helm repository fetches to fail during a deployment window. How do you mitigate the failure and ensure the release proceeds reliably?
17. A Helm chart uses a deprecated API version and fails on a new Kubernetes version. How do you update the chart and handle the existing release lifecycle in the cluster?
18. A production rollout of a critical service is blocked by `Helm dependencies missing`. How do you coordinate chart dependency management and avoid partial deployment failures?
19. A team is using Helm to deploy applications with different values per region. How do you ensure consistent and compliant configuration across all regions while avoiding manual mistakes?
20. A release needs to support zero downtime during a major config migration. What Helm strategies and Kubernetes rollout patterns do you use to achieve that in production?
21. A Helm chart uses a `post-install` webhook that fails in one region only. How do you diagnose the regional difference and ensure the chart remains deployable globally?
22. A Helm release history shows many failed revisions and long retention. What cleanup policies do you apply to keep the deployment history manageable and avoid upgrade issues?
23. A production issue arises from a Helm chart that uses empty `values.yaml` defaults. How do you harden the chart to prevent incorrect default deployments in enterprise environments?
24. A security team requires all Helm charts to be reviewed for cluster-wide resource creation. How do you audit and enforce safe chart practices in a large organization?
25. A critical Helm deployment depends on secret values from a vault, and the vault integration is failing. How do you recover the deployment and ensure the Helm release remains consistent?''',
    'helm-troubleshooting/README.md': '''# Helm Troubleshooting Questions

1. A production Helm upgrade fails with `manifest contains a resource that already exists`. How do you identify the conflicting resource and recover the release safely?
2. A release is stuck in `pending-install` after a network failure while Helm was applying changes. What steps do you take to resume or rollback the release without corrupting cluster state?
3. A Helm chart template starts producing invalid YAML due to unexpected input values. How do you trace the source of the values and fix the chart rendering in the pipeline?
4. The Helm `dry-run` validation passes, but the actual upgrade fails in production with a forbidden error on a CRD. How do you reconcile the difference and resolve the root cause?
5. A cluster report shows many Helm releases in the `FAILED` state after an automated job. How do you clean up the releases and prevent the same failure mode from recurring?
6. A production incident occurs when Helm fails to install a chart because the repository is unreachable. How do you manage repository availability and release retries in a deployment pipeline?
7. A Helm chart fails on `apiVersion` mismatch only when deployed to one environment. How do you debug environment-specific differences and maintain cross-version compatibility?
8. A release rollback via Helm leaves stale resources from the failed upgrade. What is your process for safely cleaning up those resources while restoring a stable deployment?
9. A Helm chart's post-upgrade hook is failing due to missing service account permissions. How do you identify the permission gap and correct the hook execution path?
10. A Helm release is in a bad state because the underlying Kubernetes resources were deleted manually. What corrective actions do you take to reconcile the release with the cluster?
11. Your troubleshooting shows that Helm is installing a chart with a duplicate release name because of pipeline concurrency. How do you fix the pipeline and ensure safe serial deployment semantics?
12. A Helm upgrade times out intermittently only in production. How do you determine whether the underlying timeout is caused by workload readiness, Kubernetes API latency, or Helm client-server communication?
13. A production ingress resource created by Helm is missing annotations after a chart upgrade. How do you inspect the merging behavior and preserve critical annotations across releases?
14. A Helm chart uses shared library charts and one dependency changes behavior unexpectedly. How do you debug the dependency tree and ensure consistent chart composition?
15. A release fails because a Helm hook creates a resource already managed by another chart. How do you resolve the ownership conflict and stabilize the deployment?
16. A chart upgrade is blocked by a `Job` hook that rewrites existing secrets. How do you diagnose the hook order and protect secrets during Helm troubleshooting?
17. A manual fix is needed because Helm ignored a changed field on an immutable resource. What is your approach to identify immutable fields and avoid future Helm upgrade surprises?
18. A Helm hook-based migration is failing during a production release. How do you debug the hook logs and decide whether to continue, rollback, or patch the migration?
19. A production cluster has multiple Helm versions installed and release behavior differs between environments. How do you standardize Helm usage and minimize version skew risk?
20. A Helm chart release is failing due to a `values.yaml` merge conflict in GitOps. How do you resolve the conflict and ensure the correct values are applied to production.
21. A Helm release is being deployed with dynamic `--set` values from a CI pipeline and one key is missing. How do you troubleshoot the effective rendered manifest and fix the pipeline.
22. A release is failing because a custom Helm plugin used in the pipeline behaves differently in one cluster. How do you validate the plugin behavior and remove brittle dependencies.
23. A production incident occurs because a Helm chart value was mistakenly committed with sensitive data. What remediation steps do you take and how do you prevent secrets from entering charts again?
24. A Helm release upgrade introduces an unneeded CRD, causing cluster-level clutter. How do you detect and remediate the CRD ownership and chart manifest issue.
25. A rollback on a failed Helm deployment takes too long in production. How do you optimize Helm release lifecycle policies and failure recovery procedures?''',
    'helm-production-scenarios/README.md': '''# Helm Production Scenario Questions

1. In a production rollout, a Helm chart upgrade of a stateful application must preserve data integrity while changing volume claim templates. How do you validate the Helm strategy and Kubernetes semantics for the migration?
2. Your team needs to deploy a critical service across multiple namespaces using a single Helm chart. What enterprise chart design patterns help maintain consistency and avoid namespace-level collisions?
3. A production platform uses Helm to bootstrap cluster-level resources and namespace-level services. How do you structure charts and release lifecycles to avoid order-of-creation failures?
4. A Helm release must support different cloud provider storage classes in each region. What templating and values strategies do you use to manage regional differences while avoiding operational drift?
5. A production security requirement dictates that Helm chart defaults must not grant cluster-admin privileges. How do you enforce this in chart design and validate existing installed releases?
6. Your enterprise rollout includes canary deployments via Helm values and Kubernetes rollout strategy. What chart patterns and governance controls ensure the canary remains safe in production?
7. A Helm chart deployment must survive occasional GitOps sync delays without causing drift. How do you design the chart and release lifecycle to be resilient to reconciliation timing?
8. A production incident occurs because the Helm chart created a daemonset with host network access. How do you evaluate the risk and propose safer alternatives for the required functionality?
9. A Helm chart for a distributed service requires custom resource definitions and associated webhooks. How do you validate the install order and error handling to avoid production failures?
10. A platform team is using Helm to manage ingress and service mesh gateway resources together. What chart organization and values patterns reduce the risk of misrouting and certificate failures?
11. A Helm release must allow temporary overrides for emergency fixes while preserving the base chart. How do you manage override values and prevent accidental long-lived drift?
12. A large enterprise production deployment uses Helm umbrella charts. What are the key operational challenges and how do you structure the umbrella to avoid dependency complexity?
13. A Helm chart is used for deploying observability stacks in production. How do you ensure the chart can scale, manage resource usage, and handle optional components safely?
14. A production migration requires switching an application from one ingress implementation to another. How do you orchestrate the Helm release and Kubernetes resources to avoid downtime?
15. A Helm-backed deployment needs to satisfy a strong compliance standard for resource naming and labels. How do you enforce naming conventions in the chart and verify existing deployments?
16. A Helm chart must support both staging and production configuration from the same codebase. What values management and environment separation patterns do you employ?
17. A critical Helm deployment requires a rollback window across a busy release cycle. How do you define rollback criteria, and how do you structure the chart to allow safe rollbacks?
18. A Helm chart includes a migration job that writes secrets. How do you ensure the job runs only once and does not expose secrets in the release history?
19. A production rollout of a complex service needs zero downtime across multiple teams. How do you coordinate Helm releases, Kubernetes readiness probes, and incremental traffic shifts?
20. A Helm chart must support an enterprise multi-cluster deployment model with shared and cluster-scoped resources. How do you design the chart to work reliably across clusters?
21. Your team needs to deploy a service that uses an Istio gateway and traditional ingress together. How do you manage the Helm chart structure and values to avoid inconsistent route definitions?
22. A critical platform rollout depends on the Helm chart handling both stateful and stateless components. What testing and production validation do you perform to ensure correct ordering and stability?
23. A compliance requirement mandates detailed Helm release audit trails. What operational changes do you make to Helm usage and chart management to satisfy that requirement?
24. A production Helm chart uses config maps for feature flags and one update causes unexpected application behavior. How do you debug the rollout and recommend safer feature-flag deployment patterns?
25. A Helm chart needs to support a gradual release of service mesh sidecars. How do you structure the chart and deployment process to enable safe incremental injection?''',
    'istio/README.md': '''# Istio Questions

1. A production Istio control plane becomes unhealthy after a configuration change and data plane sidecars start failing to connect. How do you isolate whether the issue is in Pilot, Citadel, or Envoy bootstrap configuration?
2. Your service mesh is experiencing cascading 502 errors after a gateway certificate rotation. How do you validate the certificate chain, gateway configuration, and sidecar trust on the data plane?
3. During a high-traffic event, Istio telemetry and control plane API calls saturate the cluster. What strategies do you use to scale the Istio control plane and reduce sidecar injection pressure?
4. A production deployment of Istio causes some services to lose internal DNS resolution. How do you determine whether the issue is in the sidecar DNS capture, `dnsPolicy`, or the underlying Kubernetes CoreDNS setup?
5. An Istio rollout triggers a partial mesh split where only some sidecars receive the updated config. How do you debug the rollout and ensure consistent configuration across the mesh?
6. A service behind Istio starts timing out only when requests traverse the ingress gateway. What Istio-specific and Kubernetes-level checks do you perform to locate the latency source?
7. A mesh sidecar injection failure leaves some pods without proxies in production. How do you detect the unset sidecars and recover the service without disrupting healthy workloads?
8. A security incident occurs because Istio mTLS is not enforced for internal traffic. How do you validate policy enforcement, trust domain settings, and mesh-wide coverage?
9. A production service uses Istio retries and gets duplicate requests leading to backend consistency issues. How do you adjust retry behavior and diagnose whether the issue is client-side or gateway-side?
10. A canary deployment with Istio destination rules results in unstable traffic splits. What do you inspect in the VirtualService, DestinationRule, and gateway configuration?
11. Istio pilot is restarting repeatedly in a production control plane. What logs and configuration states help you determine whether the problem is control plane resource exhaustion or invalid xDS updates?
12. A multi-cluster Istio environment loses east-west connectivity after a mesh expansion. How do you reconcile service entries, gateways, and mutual trust across clusters?
13. Your enterprise mesh operates with strict sidecar injection policies and one service fails because the webhook is rejecting valid pods. How do you debug the webhook admission flow and the service’s injection labels?
14. A service mesh update introduces a new telemetry format and breaks legacy tracing. How do you manage the transition while preserving production observability?
15. A production Istio mesh has inconsistent `DestinationRule` subsets and experiences service routing anomalies. What debugging process reveals whether the issue is config duplication, label mismatch, or gateway ordering?
16. A security review requires disabling permissive TLS mode in Istio. What operational checks ensure workloads can still communicate and the mesh policies remain valid?
17. A traffic surge reveals that Istio sidecar proxy CPU use is the dominant cost. How do you tune Envoy and Istio settings to reduce overhead while maintaining reliability?
18. A failure in Istio `Mixer`-style policy enforcement causes traffic to be blocked. What modern Istio control plane components do you inspect and how do you recover the service safely?
19. A production service shows 5xx errors only when a request crosses two Istio gateways. How do you validate gateway configuration, certificate trust, and route propagation?
20. A mesh policy rollout accidentally changes the `DestinationRule` subset labels for a critical service. How do you identify the misconfiguration and restore correct traffic routing?''',
    'istio-traffic-management/README.md': '''# Istio Traffic Management Questions

1. A weighted canary rollout using Istio VirtualService sends a higher percentage of traffic to the old version than configured. How do you debug the traffic routing rules and gateway configuration?
2. A cross-region Istio deployment needs to fail over traffic gracefully when one cluster becomes unreachable. What traffic management and multi-cluster routing options do you recommend?
3. A production deployment of Istio destination rules causes stale endpoint resolution and intermittent 404s. How do you troubleshoot subset resolution and service discovery consistency?
4. A blue-green deployment with Istio gateway and virtual services is failing because the new version is not receiving traffic. What checks do you perform on gateway host matching, virtual service precedence, and service labels?
5. A traffic management regression causes requests to be routed to a deprecated service subset. How do you identify the offending Istio resource and roll back the route safely?
6. A production ingress gateway is configured with `port name` mismatches for HTTP/HTTPS and traffic drops as a result. How do you diagnose the gateway and service port naming issues?
7. A service is experiencing request spikes only from one Istio gateway. How do you determine whether the problem is gateway load balancing, route tables, or client DNS resolution?
8. A complex service mesh route uses header-based traffic splitting and it stops matching after a config change. How do you validate the header extraction and match conditions in the Istio VirtualService?
9. A policy-driven traffic shifting strategy is causing disruptions because Istio retries amplify errors. How do you tune retry and timeout policies for production stability?
10. A production environment requires zero-downtime switchovers between clusters using Istio. How do you design the routing and DNS strategy to support this requirement reliably?''',
}

for path, content in files.items():
    target = base / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding='utf-8')

print(f'Created {len(files)} files')
