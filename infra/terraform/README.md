# Terraform (Multi-Cloud) - MVP

This folder contains minimal Terraform templates to run the MVP on AWS, Azure, GCP, and Oracle Cloud.
The approach is simple on purpose: a single VM installs Docker and runs the cloud compose file.

Notes:
- This is for development or internal MVP only.
- Restrict inbound access to trusted IPs.
- Do not expose Postgres or Neo4j publicly.
- Use synthetic data only.

Common variables across providers:
- app_repo: Git URL for this repository
- app_ref: Git ref to deploy (tag/branch/commit)
- admin_cidr: IP range allowed to access the VM (default is 0.0.0.0/0, tighten this)

Compose file used by cloud VMs:
- infra/docker/docker-compose.cloud.yml

Quick start (example):
1) Configure provider credentials
2) cd into a provider folder
3) terraform init
4) terraform apply -var "app_repo=..." -var "app_ref=main"
