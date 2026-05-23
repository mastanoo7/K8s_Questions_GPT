# Hybrid Cloud Questions

1. A hybrid-cloud Kubernetes deployment is failing due to inconsistent CNI behavior across on-prem and cloud clusters. How do you diagnose and align network configuration across the hybrid footprint?
2. A production service spans an on-prem cluster and a cloud cluster, and requests are being routed to the wrong environment. How do you correct the routing and ensure consistent service discovery?
3. A hybrid-cloud rollout is blocked by differing storage class capabilities. How do you architect data persistence for workloads across both environments?
4. A compliance audit demands that sensitive data remain on-prem while other workloads run in the cloud. How do you design a hybrid Kubernetes deployment to satisfy that requirement?
5. A hybrid-cloud platform needs centralized observability, but the cloud cluster is missing logs. How do you unify the telemetry pipeline without overloading network egress?
6. A hybrid cluster migration requires consistent node labels and taints between environments. How do you normalize the platform metadata to support scheduler decisions?
7. A production outage happens because the on-prem and cloud clusters use different DNS suffixes. How do you resolve cross-environment name resolution for hybrid services?
8. A hybrid-cloud security requirement requires identical admission policies in both clusters. How do you deploy and validate policies across the two environments?
9. A hybrid-cloud environment uses separate GitOps pipelines and they drift. How do you synchronize the pipelines and prevent divergent production state?
10. A cloud-native workload fails in the hybrid environment because API server versions differ. How do you handle version skew and maintain compatibility across clusters?
11. A hybrid deployment must support failover from on-prem to cloud. What operational and networking mechanisms do you build for the failover?
12. A hybrid-cloud observability stack is experiencing high cost due to duplicated data transfer. How do you optimize telemetry collection and storage?
13. A production hybrid environment uses different ingress strategies in each cluster. How do you make traffic management consistent and reliable across both?
14. A hybrid-cloud platform requires shared secrets, but secret management systems differ. How do you design secure secret distribution that works in both environments?
15. A hybrid cluster is failing to scale because the cloud cluster autoscaler behaves differently than the on-prem autoscaler. How do you align scaling behavior and capacity planning?
16. A hybrid-cloud service is suffering from inconsistent policy enforcement across regions. How do you enforce unified security controls?
17. A hybrid-cloud deployment needs consistent service mesh policies across environments. How do you manage mesh configuration drift and support multi-cluster traffic?
18. A production hybrid-cloud rollout exposes differences in node provisioning times. How do you design the deployment process to account for the slower environment?
19. A hybrid-cloud application must obey data residency controls while still offering global access. How do you design the service placement and traffic path?
20. An on-prem cluster has limited external IP capacity, but cloud services require external endpoints. How do you architect ingress and egress strategies for the hybrid topology?
21. A hybrid-cloud environment requires failover testing without impacting production. How do you plan and execute the tests safely?
22. A hybrid-cloud cluster alert is only fired in one environment due to missing monitoring connectors. How do you reconcile the observability configuration?
23. A hybrid-cloud deployment is affected by network latency between regions. How do you tune application and cluster architecture to handle it gracefully?
24. A hybrid-cloud security incident requires immediate traffic isolation. What operational controls do you use to isolate traffic without breaking critical services?
25. A hybrid-cloud platform wants to standardize on a single control plane version. What compatibility risks do you consider and how do you manage the upgrade path?