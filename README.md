# campus_devops
Initial campus devops project
                    🔄 END-TO-END WORKFLOW
                              │
    👨‍💻 Developer writes code
         │
         ▼
    🔵 git push to GitHub
         │
         ▼
    🟢 GitHub Actions triggered
         ├── Lint + test
         ├── Build Docker image
         ├── Scan (Trivy)
         ├── Sign (cosign)
         ├── Push to registry
         │
         ├──────────────────────────┐
         ▼                          ▼
    🟡 Deploy to STAGING        🟠 Deploy to PRODUCTION
    (auto, on K3s)              (manual approval)
         │                          │
         ▼                          ▼
    🟡 K3s cluster              🟠 EKS/ECS
    ├── namespace: staging      ├── namespace: prod-<app>
    ├── 2 replicas              ├── 2+ replicas
    ├── Ingress + TLS           ├── ALB + TLS
    └── PVC for data            └── RDS + EBS/EFS
         │                          │
         └────────────┬─────────────┘
                      ▼
              🔴 MONITORING
              ├── Prometheus metrics
              ├── Grafana dashboards
              ├── Alerts → email/SNS
              └── Logs aggregated
                      │
                      ▼
              ⚪ USER ACCESSES APP
              ├── Staging: https://student-staging.desc.local
              └── Production: https://student.desc.edu.pk
                      │
                      ▼
              📊 SUPPORT (12 months)
              ├── Incident response
              ├── Patching
              ├── Monthly reports
              └── Quarterly reviews
