# LBG Banking Microservices – DevOps Project

## 1. Project Overview

A demonstration digital banking application built using a microservices architecture and DevOps practices.

The project demonstrates the end-to-end DevOps lifecycle, including application development, containerization, automated testing, container security scanning, CI/CD, Kubernetes deployment, GitOps-based continuous delivery, infrastructure configuration, and monitoring.

The application consists of four independent Python Flask microservices.

**Project objective:** Demonstrate how modern DevOps tools and cloud technologies can be integrated to automate application delivery and deployment.

> **Project status:** The implementation and cloud deployment exercises have been completed. AWS and Azure cloud infrastructure has been decommissioned to avoid ongoing costs. Source code, deployment configurations, and project documentation are retained in this GitHub repository. No live environment is currently running.

## 2. Application Microservices

| Service | Responsibility | Port |
|---|---|---:|
| Customer Service | Customer information management | 5000 |
| Account Service | Account information management | 5001 |
| Payment Service | Payment-related operations | 5002 |
| Notification Service | Banking notification operations | 5003 |

Each service has its own application code, dependencies, and Dockerfile.

The application uses Python, Flask, and database integration components.

This is a learning project. It does not process real banking transactions.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Flask | Microservices framework |
| Git and GitHub | Source code management |
| GitHub Actions | CI/CD automation |
| Azure DevOps | Pipeline configuration |
| Docker | Containerization |
| Trivy | Container vulnerability scanning |
| Amazon EKS | Managed Kubernetes deployment |
| Kubernetes | Container orchestration |
| Helm | Kubernetes application packaging |
| ArgoCD | GitOps-based continuous delivery |
| Azure Container Registry | Container image storage |
| Azure SQL Database | Relational database integration |
| Terraform | Infrastructure as Code configuration |
| Prometheus | Metrics collection |
| Grafana | Monitoring and visualization |
| Pytest | Automated application testing |

## 4. Project Architecture

The project follows a microservices-based architecture with automated CI/CD and GitOps deployment.

### High-level workflow
                    Developer
                        |
                        v
                   GitHub Repo
                        |
                        v
                 GitHub Actions
                        |
             +----------+----------+
             |          |          |
             v          v          v
          Python      Docker     Trivy
          Tests       Build      Scan
                        |
                        v
                Azure Container
                   Registry
                        |
                        v
                  Container
                   Images

       GitHub Repo (Helm Chart + GitOps Manifest)
                        |
                        v
                     ArgoCD
                        |
                        v
                   Amazon EKS
                        |
                     Kubernetes
                        |
                  Banking Namespace
                        |
           +------------+------------+
           |            |            |
           v            v            v
        Customer      Account      Payment
        Service       Service      Service
                                      |
                                 Notification
                                   Service

                Prometheus + Grafana
                    Monitoring

*This represents the previously deployed architecture. The cloud resources shown are no longer active.*

## 5. End-to-End DevOps Workflow

### Step 1: Source Code Management

- Application source code is maintained in GitHub.
- Feature development is managed through a dedicated Git branch.
- GitHub Actions is triggered by configured push and pull request events.

### Step 2: Continuous Integration

GitHub Actions performs:

- Repository checkout.
- Python 3.12 setup.
- Dependency installation.
- Python syntax validation.
- Automated testing using Pytest.

### Step 3: Docker Containerization

Docker images are built independently for all four microservices.

Image tags use the Git commit SHA to support version identification.

### Step 4: Container Security Scanning

Trivy scans the built images for operating system and application library vulnerabilities.

The workflow reports HIGH and CRITICAL findings. Its current configuration does not fail the pipeline based on those findings.

### Step 5: Azure Authentication

GitHub Actions uses Azure Login with OpenID Connect (OIDC) authentication.

This avoids storing a long-lived Azure client secret in the workflow.

### Step 6: Container Image Publishing

The pipeline authenticates to Azure Container Registry and pushes the four service images.

This publishing stage is configured for pushes to the feature branch.

### Step 7: Kubernetes Deployment

The application was deployed to Amazon EKS.

Kubernetes Deployment objects manage application pods, while ClusterIP Services provide internal service networking.

### Step 8: Helm Deployment

Helm packages the application Kubernetes resources into a reusable chart.

The chart defines:

- Deployment configurations.
- Container image repositories and tags.
- Replica counts.
- Container ports.
- Kubernetes Services.

### Step 9: GitOps with ArgoCD

ArgoCD monitors the configured GitHub repository and Helm chart.

The ArgoCD Application uses:

- Repository: This GitHub repository.
- Branch: `feature/azure-ai-devops-project`.
- Chart path: `helm/banking-microservices`.
- Application: `banking`.
- Namespace: `banking`.

ArgoCD was configured to synchronize the desired application state from Git.

### Step 10: Monitoring and Observability

Prometheus and Grafana were deployed for application and Kubernetes monitoring.

The monitoring implementation included CPU and memory metrics, dashboard visualization, and email alert configuration.

Grafana persistence was not successfully configured, so dashboard and alert configuration durability across pod recreation was not established.

## 6. Repository Structure

```text
lbg-banking-devops/
|
|-- .github/
|   |-- workflows/
|       |-- ci.yml
|
|-- customer-service/
|-- account-service/
|-- payment-service/
|-- notification-service/
|
|-- kubernetes/
|   |-- customer deployment and service
|   |-- account deployment and service
|   |-- payment deployment and service
|   |-- notification deployment and service
|
|-- helm/
|   |-- banking-microservices/
|       |-- templates/
|       |-- Chart.yaml
|       |-- values.yaml
|
|-- gitops/
|   |-- banking/
|       |-- application.yaml
|
|-- terraform/
|   |-- environments/
|   |-- scripts/
|   |-- main.tf
|   |-- providers.tf
|   |-- variables.tf
|   |-- outputs.tf
|
|-- tests/
|   |-- test_customer_service.py
|   |-- test_account_service.py
|   |-- test_payment_service.py
|   |-- test_notification_service.py
|
|-- azure-pipelines.yml
|-- docker-compose.yml
|-- .gitignore
|-- README.md
```

## 7. Infrastructure as Code

Terraform configuration is included using the AzureRM provider.

The current `main.tf` declares an Azure Resource Group.

The provider configuration also contains an Azure Storage backend definition for Terraform state.

The Terraform configuration is retained for learning and reference. Its previous remote backend and cloud infrastructure are no longer available.

## 8. Security Practices

The project demonstrates:

- GitHub repository-based source control.
- Environment variables for application configuration.
- GitHub Actions secrets for Azure authentication parameters.
- OIDC-based Azure authentication.
- Trivy container image vulnerability scanning.
- Docker image versioning using Git commit SHA.
- `.gitignore` rules for local environment files, secrets, Terraform state, and generated artifacts.

Never commit passwords, access tokens, database credentials, private keys, or other authentication secrets.

## 9. Current Project Status

| Component | Implementation status |
|---|---|
| Four Flask microservices | Completed |
| Docker containerization | Completed |
| Automated Python tests | Implemented |
| GitHub Actions CI pipeline | Implemented |
| Trivy image scanning | Implemented |
| Azure OIDC authentication | Implemented |
| ACR image publishing | Previously executed |
| Amazon EKS deployment | Previously completed |
| Kubernetes services and deployments | Previously deployed |
| Helm packaging | Completed |
| ArgoCD GitOps integration | Previously synchronized |
| Prometheus and Grafana | Previously deployed |
| Grafana persistence | Not completed |
| Terraform configuration | Retained; current configuration declares resource group |
| Cloud infrastructure | Decommissioned |

## 10. Important Notes

- AWS EKS and associated infrastructure have been deleted.
- The Azure resource group and its associated resources have been deleted.
- The GitHub repository and source code are retained.
- The existing cloud deployment workflow requires the relevant cloud infrastructure, registry, permissions, and GitHub configuration to be recreated before it can run successfully again.
- No active cloud deployment or live application endpoint is currently available.
- The project is intended for educational, demonstration, and interview discussion purposes.

## 11. Learning Outcomes

This project provided practical experience with:

1. Designing a microservices application.
2. Building and managing Docker images.
3. Automating CI/CD using GitHub Actions.
4. Implementing container vulnerability scanning.
5. Integrating GitHub OIDC with Azure.
6. Deploying containerized applications on Kubernetes.
7. Managing deployments using Helm.
8. Implementing GitOps using ArgoCD.
9. Configuring infrastructure using Terraform.
10. Monitoring applications using Prometheus and Grafana.
11. Troubleshooting cloud, container, and Kubernetes deployment issues.

---

**Repository:** [lbg-banking-devops](https://github.com/anushkasuryavanshi2-hash/lbg-banking-devops)

**Branch:** `feature/azure-ai-devops-project`