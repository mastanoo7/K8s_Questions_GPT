# CNI Questions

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
25. A managed CNI provider changes its upstream configuration, and your cluster begins to drop UDP traffic. How do you validate whether the issue is due to CNI policy changes or application behavior?