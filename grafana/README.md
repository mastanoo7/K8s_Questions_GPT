# Grafana Questions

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
25. A Grafana deployment must support a hybrid cloud observability model. What architectural choices do you make to balance local dashboards, shared metrics, and network cost?