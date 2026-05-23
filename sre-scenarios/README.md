# SRE Scenarios Questions

1. A critical service is down due to a Kubernetes control plane outage during a major sales event. How do you prioritize actions and communicate with stakeholders while restoring service?
2. The SRE team discovers that a pod crash loop is caused by a resource request mismatch in production. How do you diagnose the root cause and ensure the fix prevents future noisy neighbor effects?
3. A production outage is traced to a misconfigured `PodDisruptionBudget` during routine maintenance. How do you adjust the budget and the maintenance plan to prevent future outages?
4. A cluster autoscaler fails to launch nodes during a traffic spike. What immediate remediation do you execute and what long-term changes do you recommend?
5. A service is degraded because the platform’s chaos engineering experiment accidentally took down a dependency. How do you recover and what controls do you add to avoid unsafe experiment scope?
6. An SRE postmortem reveals that alerts were not actionable and caused alert fatigue. How do you redesign the alerting model and incident response process?
7. A production release is blocked by an unresolved security issue in the Kubernetes platform. How do you weigh the risk of delaying the release versus applying a mitigation workaround?
8. A major incident occurs because the backup system failed silently. How do you improve monitoring, testing, and operational ownership of the backup pipeline?
9. SRE leadership asks for a service reliability scorecard. What production metrics and incident data do you include from Kubernetes, networking, and observability?
10. A compliance audit requires documented runbooks for Kubernetes outages. What runbooks do you prioritize and how do you keep them aligned with the current platform state?
11. An SRE on-call rotation is overwhelmed by noisy pod restart alerts. How do you reduce noise and surface only actionable failures?
12. A service is suffering from repeated `OOMKilled` failures in production. How do you identify the failure pattern and coordinate both a platform and application fix?
13. A large-scale cluster is showing memory pressure across nodes, and the SRE team needs to decide whether to scale or rebalance. What data drives the decision?
14. An incident demonstrates that the service mesh degraded performance under load. How do you capture the failure mode and recommend a more resilient mesh deployment?
15. A production outage is caused by a GitOps sync that applied a bad manifest. How do you recover and improve GitOps safeguards?
16. A major change requires zero-downtime deployment in a fragile cluster. What SRE playbook steps do you follow to minimize risk and validate the deployment?
17. A senior SRE wants to document an incident involving cross-cluster traffic failure. What evidence should be included and what operational recommendations should be made?
18. The business needs to reduce hosting costs without harming availability. How do you approach the optimization in a way that preserves SLOs and reduces risk?
19. A catastrophic message queue backlog occurs after a Kubernetes outage. How do you coordinate workload recovery and prevent thrashing while the cluster recovers?
20. A platform-wide incident has unclear root cause across Kubernetes, network, and storage. How do you structure the investigation and keep the incident response team aligned?
21. A production system requires a reliability review before an upcoming holiday. What areas do you assess in the Kubernetes platform and what mitigations do you recommend?
22. An SRE team wants to introduce service-level objectives for a Kubernetes-native service. What operational metrics and reliability indicators are most important?
23. A runbook was executed incorrectly during an outage because it lacked dependency context. How do you improve runbook quality and reduce operator error?
24. A compliance request requires SRE teams to provide audit evidence for platform changes. How do you manage change control and operational transparency for Kubernetes upgrades?
25. A multi-cluster failover is required for a critical service. How do you validate the failover plan, execute the test, and document the results?