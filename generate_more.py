from pathlib import Path
base = Path('d:/K8s_Questions')
files = {
    'istio-security/README.md': '''# Istio Security Questions

1. Istio mTLS is enabled in strict mode and a production service begins failing because its sidecar certificate was not rotated. How do you identify the trust chain failure and restore connectivity without disabling mTLS?
2. A global enterprise mesh rejects traffic from a remote cluster due to mismatched Istio trust domains. How do you diagnose the domain mismatch and correct the cross-cluster certificate configuration?
3. A security incident reveals that an Istio ingress gateway is accepting requests without authorization from an external load balancer. What control plane and gateway policies do you inspect to close the exposure?
4. A deployment of Istio AuthorizationPolicy causes one tenant’s service to lose access to a shared backend. How do you debug policy evaluation order and ensure least-privilege access while preserving service continuity?
5. Your audit shows that Envoy sidecars are skipping JWT validation on a critical API route. What production checks do you perform to validate the Istio RequestAuthentication and AuthorizationPolicy pipeline?
6. An Istio authorization policy was misapplied because of label mismatch, and the service mesh routes were blocked. How do you recover the service and strengthen policy rollout safety?
7. A workload is unexpectedly permitted access after a new peer authentication policy was created. How do you determine whether the policy is being overridden by a global mesh policy or endpoint-specific settings?
8. Istio control plane pods are crash-looping after a new CNI network policy blocks their service account tokens. How do you trace the failure from Kubernetes RBAC to Istio identity provisioning?
9. A production mesh requires compliance logging for all inbound requests. What Istio telemetry and tracing configuration do you use to produce an auditable request trail without violating performance goals?
10. An Istio gateway certificate expires in one region and traffic fails. How do you restore the gateway quickly and design a resilient certificate rotation process to avoid future outages?
11. A security review finds that Istio sidecars are running as root on some nodes. How do you harden the sidecar deployment and validate that the mesh still supports all workloads?
12. A policy enforcement failure causes Istio to partially ignore namespace-level authorization. What configuration and resource precedence rules do you inspect to find the gap?
13. A malicious tenant attempts to bypass Istio mutual TLS by sending plaintext traffic to a mesh service. What Istio settings protect against this and how do you verify enforcement in production?
14. Your mesh uses Istio `PeerAuthentication` with permissive mode only during migration. One workload is still failing because it never received the proxy config. How do you identify the rollout issue and complete the migration safely?
15. An enterprise requires service-to-service access logs be retained for 12 months. How do you configure Istio and associated storage to meet this requirement while controlling cost?
16. A critical service is failing because the Istio control plane cannot validate xDS config from the pilot due to CA rotation. How do you restore the control plane and ensure future CA changes are rolled out safely?
17. A platform team wants to enforce TLS origination at the gateway but pass plaintext to internal services. How do you design the Istio policy and validate that the internal traffic path remains secure within the cluster?
18. A network security scan flags Istio sidecars listening on unexpected ports. How do you reconcile the scan findings with actual mesh traffic and adjust the deployment if needed?
19. An Istio-enabled application is failing because the `DestinationRule` TLS mode is inconsistent with the gateway config. How do you identify the mismatch and recover the route without taking the service offline?
20. A production incident is tied to sidecars accepting connections from an insecure gateway. What Istio configuration and mesh policy changes do you apply to enforce end-to-end security?
21. A compliance requirement demands all service-to-service TLS keys be rotated quarterly. How do you implement this in Istio and coordinate with workload restart behavior?
22. An Istio sidecar fails to start due to invalid admission webhook data in a restricted namespace. How do you debug the injection path and restore the namespace without weakening policy enforcement?
23. Your mesh uses Envoy external authorization and one region reports high latency due to auth server timeouts. How do you balance authorization availability with mesh security and avoid cascading failures?
24. A cluster-wide security policy requires disabling permissive routing in Istio. How do you validate the effect on legacy workloads and make the configuration change with minimal disruption?
25. A critical production path is failing because an Istio `AuthorizationPolicy` denies traffic only when a request traverses the ingress gateway. How do you verify the policy scope and fix the denial without affecting internal service traffic?''',
    'istio-troubleshooting/README.md': '''# Istio Troubleshooting Questions

1. After an Istio upgrade, several services begin reporting `upstream connect error or disconnect/reset before headers. reset reason: connection failure`. How do you triage this with Envoy logs, VirtualService rules, and gateway configuration?
2. A production Istio mesh shows a high rate of `503` errors only for traffic leaving through the egress gateway. What should you inspect in the mesh and external service connectivity path?
3. An Istio sidecar fails to receive configuration updates and remains on stale routing rules. What control plane elements do you examine to restore xDS delivery?
4. A service behind Istio starts showing `503 upstream connect error` only after sidecar injection was enabled. How do you determine whether the issue is proxy bootstrap, cluster definition, or application readiness?
5. An Istio gateway is not forwarding traffic to the correct subset after a `DestinationRule` update. What troubleshooting steps help you find out whether the issue is route precedence or subset label mismatch?
6. Production tracing shows missing spans for some Istio virtual service routes. How do you debug whether the problem is with the proxy, tracer injection, or backend instrumentation?
7. Istio telemetry metrics suddenly stop emitting for a set of workloads. What components and logs help you identify whether the issue is in the Mixer replacement, Prometheus scraping, or proxy stats exposure?
8. A multi-cluster Istio mesh loses service discovery for one remote cluster after network instability. How do you restore connectivity and prove that the cross-cluster gateway and service entries are healthy?
9. A canary deployment using Istio aborts traffic shifts and the old version remains active. What logs and resources do you inspect to understand why the virtual service update did not take effect?
10. A production mesh shows high `pilot` CPU usage and Envoy config push queues growing. How do you diagnose the control plane pressure and prevent config storm amplification?
11. A service mesh sidecar is not injected into pods despite the namespace being labeled correctly. How do you debug the injection webhook and pod creation path in production?
12. Istio sidecars are crashing with `xDS resource not found` errors after a control plane failover. What recovery steps do you take and which cluster states are most important?
13. A production issue surfaces when gateway TLS termination works but backend mTLS fails. What configuration layers do you check to find the mismatch?
14. A debug run reveals that one Istio sidecar has an incorrect mesh ID. How do you isolate the source of the misconfiguration and repair the mesh identity for that workload?
15. An Istio `DestinationRule` rewrite is ignored after a configuration change. What is the likely cause and how do you validate the effective configuration exposed to Envoy?
16. A platform update changes the Istio `Sidecar` resource scope and traffic stops flowing for some services. How do you determine whether the issue is due to ingress/egress isolation or service entry rules?
17. A production outage occurs because the Istio ingress gateway fails to mount its secrets. How do you recover the gateway and verify the certificate lifecycle?
18. A service is arbitrarily failing after sending weight-based requests through a `VirtualService` header match. How do you debug problematic match conditions and expected request routing?
19. The Istio control plane is saturating all proxies with config pushes as new service entries are added. How do you debug the config dissemination path and avoid performance regression?
20. A new sidecar injection template is causing pods to restart on startup due to invalid environment variables. How do you identify the invalid injection payload and fix it in production?
21. The Istio ingress gateway is serving stale hosts after a gateway definition update. How do you validate whether the gateway or the external load balancer is caching outdated config?
22. A service with a health check path begins failing only from inside the mesh. How do you determine whether the request is being rewritten by Envoy or blocked by mesh policies?
23. An Istio configuration change inadvertently disables subset routing for a critical service. How do you trace the route definition and restore the expected canary traffic behavior?
24. A production mesh experiences `connection refused` from a remote cluster after a mesh expansion. What multi-cluster reconciliation steps do you take to restore east-west service discovery?
25. A service mesh tax service fails only when traffic originates from the ingress gateway, while internal calls work. How do you inspect gateway route, virtual service and destination rule configuration to isolate the failure?''',
    'istio-observability/README.md': '''# Istio Observability Questions

1. An Istio observability pipeline fails to collect sidecar metrics after a mesh upgrade. What steps do you take to determine whether the problem is in Envoy stats, Prometheus scraping, or Istio telemetry configuration?
2. A service mesh trace shows missing spans at the gateway boundary. How do you debug the gateway tracing configuration and validate whether the issue is on the client or server side?
3. Istio telemetry logs are overwhelmed during a peak event and cause metric ingestion lag. What architecture changes do you propose to preserve observability while reducing load?
4. A production alert fires because `istio_requests_total` is missing for a critical service. How do you determine whether the collection is broken or the service is actually not receiving traffic?
5. A new Istio VirtualService rule causes dashboards to display incorrect request distribution. How do you reconcile the expected route split with the telemetry data?
6. An observability gap appears only for services injected with sidecars in a specific namespace. What debug path do you follow for injection config and namespace-level telemetry settings?
7. A mesh telemetry backend is failing because the sidecars are emitting unrecognized metrics names after a config change. How do you validate the metric schema and the relevant Istio adapter configuration?
8. Prometheus scraping of Istio control plane pods begins failing due to target label changes. How do you recover the scrape config and ensure the control plane remains observable?
9. An Istio deployment uses distributed tracing, but one region’s traces are dropped at the collector. What network and exporter checks do you perform to find the cause?
10. A production service is missing envoy access logs for requests routed through a gateway. How do you verify sidecar and gateway log configuration and explain the absent logs?
11. A mesh telemetry platform hits large query latency because the metric cardinality increased after a mesh rollout. How do you contain the cardinality growth while preserving essential mesh telemetry?
12. A production incident reveals that Istio proxy logging level was changed to DEBUG and the observability stack is overloaded. How do you restore normal levels and validate lessons learned?
13. There is an outage in the Istio telemetry pipeline during a control plane failover. How do you maintain visibility across the failover and verify metrics continuity?
14. A compliance request requires login audit events from Istio gateways. How do you configure and validate the proxy-level logging to satisfy the requirement?
15. A new `Telemetry` API change causes one sidecar deployment to stop exporting metrics. How do you identify the incompatibility and implement a resilient rollout?
16. An Istio observability alert is failing to trigger because the rule is evaluating on the wrong time series. How do you correct the label selectors and improve operational signal quality?
17. A production tracing pipeline is showing lots of orphaned spans after a mesh config change. How do you identify the source and restore trace completeness?
18. A monitoring stack is missing Istio control plane health metrics after a namespace label update. Which targets and service discovery rules do you repair?
19. A large-scale Istio mesh uses distributed logs and one collector cluster is overloaded. How do you design log sharding and throttling for the mesh observability pipeline?
20. An Istio mesh upgrade changed the logging format and dashboards stopped working. How do you update the observability tooling and avoid future format breakage?
21. A production incident reveals that Istio metrics are not being propagated to the central Prometheus. How do you trace the exporter pipeline and restore the missing metrics?
22. A custom Istio mixer-like policy is dropping telemetry events. How do you inspect the policy execution path and recover the telemetry flow?
23. A service mesh requires retention of all request traces for security audits. What Tempo or tracing architecture do you choose to support this need without overwhelming storage?
24. An Istio ingress gateway is emitting incorrect response codes in logs. How do you correlate log entries with gateway routing config and application behavior?
25. A multi-cluster Istio observability architecture is missing cross-cluster service metrics. How do you verify the remote cluster exporters and global scrape configuration?''',
    'service-mesh/README.md': '''# Service Mesh Questions

1. A service mesh rollout in production caused high latency due to sidecar proxy CPU contention. How do you identify whether the issue is in mesh config, application behavior, or pod resource allocation?
2. A multi-tenant mesh must isolate traffic while still allowing shared platform services. What service mesh patterns do you use to enforce isolation and maintain operational flexibility?
3. A production service saw session affinity break when sidecars were introduced. How do you debug the mesh routing and rewrite behavior to restore affinity?
4. An enterprise requirement demands secure ingress and egress in the service mesh. How do you design the mesh architecture to support these boundaries without compromising availability?
5. A mesh expansion to a new cluster caused some services to fail DNS resolution. How do you investigate the cross-cluster service discovery path and ensure consistent mesh behavior?
6. A service mesh upgrade caused mismatched control plane versions across regions. How do you manage the compatibility risk and recover the mesh to a supported state?
7. A workload fails to get its sidecar injected in some namespaces because an annotation is missing. How do you detect the drift and fix the mesh injection policy safely?
8. A critical service in the mesh is not receiving traffic because of an invalid service entry. How do you validate the service entry semantics and restore the route?
9. A mesh does not support the legacy HTTP/1.0 backend and the service begins failing after sidecar injection. How do you adapt the mesh configuration or migration strategy to preserve service compatibility?
10. A production incident occurs when a service mesh gateway cannot reach its backends due to incorrect DNS. How do you trace the gateway’s resolution path and recover traffic flow?
11. A service mesh deployment uses a custom authentication policy that breaks when the policy becomes too broad. How do you refactor the policy to reduce risk while preserving security?
12. A mesh control plane becomes overloaded during a traffic surge. What scaling and throttling strategies do you apply to restore control plane health and data plane stability?
13. A service mesh must support a zero-downtime migration of an internal API from one cluster to another. What traffic management and failover mechanisms do you use?
14. Your organization requires mesh telemetry retention and access controls. How do you architect the observability layer to meet these operational requirements?
15. A mesh architecture is failing to support legacy external services due to missing egress rules. How do you align mesh policies with external connectivity requirements in production?
16. A service mesh control plane is unavailable and the data plane is still running, but traffic is degraded. How do you restore mesh health and ensure ongoing service continuity?
17. A service mesh injection webhook is inconsistent across environments. How do you validate and standardize mesh injection behavior across clusters and namespaces?
18. A production scaling issue shows that mesh sidecars are consuming too much memory on each node. What resource and mesh configuration changes do you evaluate?
19. A service mesh introduction caused a spike in deployment errors due to security policy conflicts. How do you coordinate mesh rollout with security and platform teams to avoid further outages?
20. A service mesh is used for traffic mirroring and it causes backend overload. How do you tune mirroring so the system remains performant while still supporting testing?
21. A high-cardinality service mesh monitoring setup creates large metrics volume. How do you reduce the observability noise while keeping essential mesh health signals?
22. A mesh uses a shared control plane for multiple clusters and one cluster’s policy changes affect the others. How do you redesign the architecture to enforce isolation and reduce blast radius?
23. A security incident exposes that a mesh gateway still allows plaintext traffic into a TLS domain. How do you harden the mesh ingress and validate that no insecure routes remain?
24. A service mesh config sync failure caused routes to be inconsistent between control plane replicas. How do you detect the sync issue and restore consistent data plane state?
25. A global mesh deployment must support both local and global service naming schemes. How do you design the service discovery and routing model to handle the complexity?''',
    'envoy/README.md': '''# Envoy Questions

1. A production Envoy proxy starts dropping SSL connections after a configuration reload. How do you inspect the Envoy listener config and TLS secrets to pinpoint the failure?
2. An Envoy sidecar is suddenly emitting `too many connections` errors while workload traffic remains normal. What Envoy metrics and cluster health signals help you identify the root cause?
3. Traffic through Envoy is failing only for a specific path due to a route configuration issue. How do you trace the config from the route matcher to the upstream cluster?
4. A production Envoy deployment uses dynamic configuration and starts rejecting new route updates. What management server and xDS diagnostics do you perform?
5. Envoy is returning `503` because it cannot discover healthy upstream hosts. How do you verify the cluster health checks and service discovery data feeding Envoy?
6. An Envoy proxy is failing to honor header-based routing after a config rollout. How do you validate the listener and route priority rules?
7. A production ingress uses Envoy and experiences idle connection timeouts. How do you check the connection and circuit-breaker settings to ensure long-lived requests are supported?
8. Envoy access logs show mismatched host headers for some requests. How do you reconcile the configured virtual hosts with actual incoming traffic?
9. An Envoy proxy fails to load a new certificate because the file path is invalid. How do you trace the path through the deployment and the proxy bootstrap config?
10. A production Envoy deployment is using rate limiting and legitimate traffic is being throttled. How do you validate the rate limit keys and shared memory configuration?
11. Envoy is reporting `route not found` for a service that is present. What internal state or admin endpoints do you inspect to locate the misconfiguration?
12. An Envoy proxy cluster discovers unhealthy endpoints only when backend pods are on a specific node. How do you correlate the node-level environment with the health check failures?
13. Envoy metrics show an increasing number of `upstream connection failures` during peak load. How do you decide whether the issue is backend capacity, Envoy workload, or network path quality?
14. A production configuration change causes Envoy to drop all gRPC traffic. How do you identify whether the issue is protocol naming, route matching, or HTTP/2 support?
15. Envoy admin interface is returning 503 after a config push. What does that tell you about the proxy state and how do you recover it safely?
16. A cluster with Envoy sidecars suffers from high memory usage on the proxy. What runtime settings and connection limits should you inspect to reduce memory pressure?
17. A production incident involves Envoy not routing traffic because of a missing HTTP header match. How do you debug the listener and route definitions effectively?
18. Envoy log rotation is causing the proxy to fail to write logs. How do you address the logging lifecycle in a production deployment without disrupting traffic?
19. An Envoy proxy is forwarding traffic to the wrong upstream cluster after a service rename. How do you update and verify the underlying config in a live system?
20. Production health checks for Envoy fail intermittently after a rolling restart. How do you separate proxy health issues from host-level scheduling problems?
21. Envoy is failing to enforce mutual TLS in a hybrid environment. What parts of the Envoy configuration do you verify for TLS context and certificate authority settings?
22. A deployment introduces a new Envoy `FilterChain` and traffic begins failing for certain clients. How do you validate the filter chain ordering and match conditions?
23. A production outage is traced to stale Envoy bootstrap config cached by a control plane. How do you debug the cache lifecycle and ensure new config is applied consistently?
24. Envoy is returning truncated responses after an upgrade. How do you determine whether the issue is caused by buffer limits, header size, or the new binary behavior?
25. A high-volume request path is failing intermittently with connection resets. How do you use Envoy diagnostics and network traces to isolate the root cause?''',
    'gitops/README.md': '''# GitOps Questions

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
25. A production GitOps strategy must support multiple clusters with different enforcement modes. How do you design the repository and operator configuration to avoid drift and misapplication?''',
    'argo-cd/README.md': '''# Argo CD Questions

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
25. Argo CD is being used for multi-cluster workload promotion and one cluster has stale manifests. How do you debug the cause and ensure consistent app promotion across clusters?''',
    'fluxcd/README.md': '''# FluxCD Questions

1. A FluxCD reconciliation fails because the source git repo is unreachable. What recovery steps do you take while ensuring the cluster remains stable and drift is minimized?
2. FluxCD applies a configuration change but the cluster state does not update due to Kustomize errors. How do you debug the manifests and restore sync without causing additional drift?
3. A production environment uses FluxCD to manage secrets, and a secret update fails because the secret store reference is invalid. How do you fix the configuration and maintain secure secret handling?
4. A FluxCD-backed deployment is unexpectedly deleted after a branch rename. How do you recover the application and prevent future branch-based drift?
5. FluxCD is throttled by the cluster API during reconciliation. What tuning or architecture changes can you make to reduce API server pressure?
6. A large enterprise flux instance is managing multiple clusters and one cluster stops receiving updates. How do you diagnose the cross-cluster repo sync and controller registration?
7. A production alert triggers because FluxCD detects a drift in a critical namespace. How do you assess the drift and decide whether to accept it or reconcile it?
8. FluxCD is using a HelmRelease with a broken chart dependency, and the release fails. How do you fix the chart dependency and recover the service quickly?
9. A security audit finds FluxCD is granting too broad permissions to the cluster. How do you remediate the RBAC footprint while preserving necessary reconciliation rights?
10. FluxCD uses automation for image updates and a wrong tag was promoted. How do you revoke the bad deployment and improve the image update controls?
11. FluxCD cannot apply a manifest because the target namespace is missing. How do you remediate the missing namespace in the GitOps flow and prevent the same failure from happening again?
12. A FluxCD pipeline has multiple sources and one source becomes out of date. How do you identify the stale source and fix the repo references for the impacted apps?
13. FluxCD syncs resources but the app still reports `CrashLoopBackOff`. How do you separate GitOps configuration issues from runtime application failures?
14. A FluxCD reconciliation is blocked by a missing Kustomize patch. How do you repair the patch and validate that the fix will succeed across environments?
15. A production cluster implements FluxCD with automated security policy enforcement. How do you ensure policy drift is visible and enforcement does not break critical services?
16. A branch protection rule changed and FluxCD can no longer push status updates. What do you change to restore the operator’s workflow without weakening governance?
17. FluxCD is configured with a custom health check and the application is incorrectly marked as unhealthy. How do you debug the health assessment and restore correct sync behavior?
18. A large FluxCD installation is generating many reconciliation events and increasing load. How do you scale the Flux controllers and optimize the reconciliation cadence?
19. FluxCD uses remote secret providers and one provider is unavailable. How do you maintain cluster sync while protecting secret availability?
20. A production incident requires you to roll back a FluxCD-managed release. How do you use FluxCD history and automation safely to restore the prior state?
21. FluxCD fails to apply a CRD because the API is not registered yet. How do you manage the install order of CRDs and dependent resources in GitOps?
22. FluxCD sync is delayed due to expensive resource diff calculations. What operational changes do you make to improve performance and observability?
23. FluxCD is configured with automated container image updates and a vulnerable image is promoted. How do you stop the rollout and tighten pipeline controls?
24. A compliance review asks for evidence that FluxCD changes are auditable. What GitOps controls and logging practices do you put in place?
25. FluxCD is being used in an air-gapped environment and cannot access external registries. How do you ensure the GitOps flow supports secure image pulls and revisions?''',
    'prometheus/README.md': '''# Prometheus Questions

1. Prometheus in production starts returning high query latencies and missed alerts during a traffic peak. How do you debug remote storage, scrape load, and query engine performance?
2. A production metric retention policy is changed and alerts begin firing unexpectedly because old series are still present. How do you reconcile retention, compaction, and alert rule behavior?
3. Prometheus scrape jobs for Istio control plane pods stop working after a namespace label change. What is your process to restore the scrape configuration and service discovery?
4. A large cluster has too many high-cardinality series from application labels. What mitigation strategies do you apply to prevent Prometheus performance collapse?
5. A Prometheus remote write endpoint is experiencing intermittent failures. How do you ensure the monitoring pipeline remains reliable while troubleshooting the backend?
6. Prometheus is missing critical metrics because the kubelet `metrics-server` endpoint is blocked by a network policy. How do you identify and correct the gap?
7. A production outage occurs because Prometheus alerting rules were not synchronized after a GitOps change. How do you recover the alerting state and prevent future divergence?
8. Prometheus is using too much disk due to write-ahead log growth. What tuning knobs do you adjust to stabilize the storage while preserving alerting data?
9. A Grafana dashboard shows stale metrics and the Prometheus targets appear healthy. What additional signals do you inspect to find the delay in metric ingestion?
10. A Prometheus federation setup stops receiving metrics from remote clusters. How do you validate federation configuration and cross-cluster connectivity?
11. A query in Prometheus regularly times out in production. What query performance tools and dataset analysis do you use to optimize the rule?
12. Prometheus scrape failures occur only during rolling cluster maintenance. How do you design scrape resilience and retry behavior for production stability?
13. An alert rule is triggering unexpectedly because of a counter reset in the application. How do you rewrite the rule to survive reset behavior and still capture outages?
14. A Prometheus instance loses alert delivery because the alertmanager config is invalid. How do you verify alertmanager health and restore notification delivery quickly?
15. A production system requires high availability for Prometheus with active/passive replicas. What architecture and synchronization mechanisms do you choose to prevent split-brain?
16. Prometheus is failing to scrape some pods because the service account token volume is missing. How do you diagnose the token mounting and fix the auth flow?
17. A monitoring regression shows that Prometheus no longer captures node pressure metrics after kubelet changes. How do you reconcile the endpoint changes and fix the alerting coverage?
18. A production compliance requirement demands immutable metric labels for long-term storage. How do you manage label stability and avoid cardinality explosion?
19. Prometheus is ingesting metrics from developer namespaces and causing overload. How do you implement scoping or relabeling controls to limit the impact?
20. A remote write backend is slowing down due to schema mismatch. How do you adjust the Prometheus configuration to support the backend while preserving data fidelity?
21. A Prometheus instance is being flooded with metrics from a buggy exporter. How do you throttle or filter the exporter without breaking necessary observability?
22. An alert rule references a metric that no longer exists after a deployment. How do you safely retire the rule and verify the remaining alerting coverage?
23. A performance improvement plan requires reducing Prometheus CPU usage. What tradeoffs do you consider in job intervals, scrape configs, and query resolution?
24. A production alert is missing because the label names differ between environments. How do you standardize metric labels and normalize alert rules across clusters?
25. Prometheus scrape metrics for a stateful service are delayed due to DNS resolution issues. How do you determine whether the problem is service discovery, CoreDNS, or the scrape target itself?''',
    'grafana/README.md': '''# Grafana Questions

1. A Grafana instance cannot render dashboards because the Prometheus datasource is failing TLS validation. How do you resolve the datasource connectivity while maintaining secure access?
2. A production Grafana upgrade causes some dashboards to disappear. What troubleshooting steps help you recover the dashboards and understand the cause?
3. Grafana alerts are not firing after a maintenance window, even though the underlying metrics are healthy. How do you diagnose whether the issue is Grafana alerting config or external notification delivery?
4. A shared Grafana deployment is overloaded with dashboards from multiple teams. What governance and scaling decisions do you make to restore performance?
5. A Grafana plugin introduces a security vulnerability and must be removed. How do you safely remove the plugin and validate dashboard integrity?
6. A production audit requires role-based access controls in Grafana, but permissions are inconsistent. How do you align Grafana role assignments with enterprise team boundaries?
7. Grafana is not ingesting Loki logs for a namespace, but Loki data exists. How do you determine whether the issue is in the Grafana datasource, query, or dashboard panel?
8. A critical dashboard query is returning partial data due to high cardinality. How do you optimize the query and dashboard design for production use?
9. Grafana cannot authenticate users because the OAuth provider certificate changed. How do you restore user access and validate the authentication flow?
10. A production change to Grafana provisioning causes dashboards to be recreated with broken links. How do you fix the provisioning config and recover the dashboard references?
11. Grafana alert notifications are only sent for some channels. How do you inspect the notification policy and the datasource health to find the failure?
12. A Grafana instance is running out of memory during dashboard refresh storms. What runtime tuning and dashboard design changes do you apply to reduce memory usage?
13. A compliance requirement demands all dashboard changes be audited. How do you implement Grafana audit logging and ensure the change history is available for review?
14. A production migration moves Grafana from one cluster to another and dashboard links break. How do you preserve dashboard state and link consistency during the migration?
15. A Grafana instance reports database corruption after a crash. How do you recover dashboards and validate that the restored state is complete?
16. A shared Grafana tenant wants to restrict visibility of sensitive dashboards. How do you design folder and permission structures to support this requirement?
17. A Grafana dashboard is showing abnormal values only in one region. How do you determine whether the issue is datasource config, metric labels, or local environment mismatch?
18. A large enterprise deployment requires Grafana high availability. What architecture do you choose for scalable dashboard rendering and state storage?
19. A Grafana host is under scheduled maintenance, and dashboards must remain available. How do you design Grafana redundancy and failover for production observability?
20. A Grafana query is timing out for a high-cardinality datasource. What query and dashboard tweaks do you make to restore responsiveness without losing critical insights?
21. A new dashboard template introduces invalid panel definitions. How do you catch template failures before deploying them to production teams?
22. Grafana is failing to sign in service accounts used by automation. How do you diagnose the account permissions and restore automation workflows?
23. A security team requires Grafana dashboard access through single sign-on only. How do you validate the SSO integration and maintain enterprise access controls?
24. A production incident reveals that Grafana alert muting was left on too long. How do you improve alert lifecycle management and prevent prolonged suppression?
25. A Grafana deployment must support a hybrid cloud observability model. What architectural choices do you make to balance local dashboards, shared metrics, and network cost?''',
}
for path, content in files.items():
    target = base / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding='utf-8')
print(f'Created {len(files)} files')
