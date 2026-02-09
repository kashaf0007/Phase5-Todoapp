# Cloud Infrastructure

## Skill Description
Sets up and manages cloud infrastructure for the event-driven Todo application on AKS, GKE, or OKE, ensuring production parity with local deployments as mandated by the Phase V Constitution.

## Capabilities
- Provision cloud Kubernetes cluster (AKS, GKE, or OKE)
- Configure cloud-specific networking and security settings
- Set up cloud-based Kafka infrastructure (Redpanda Cloud, Confluent Cloud, etc.)
- Configure cloud storage and databases if needed
- Set up cloud monitoring and logging
- Implement CI/CD pipeline using GitHub Actions as required
- Configure cloud load balancers and ingress controllers
- Manage cloud-specific secrets and credentials

## Constraints & Guidelines
- **NO MANUAL CODING**: Must follow the Spec → Plan → Tasks → Claude Code workflow
- **DAPR-FIRST**: All services must use Dapr building blocks as specified in Section 7.1
- Maintain identical architecture between local and cloud deployments (Article V - Production Parity)
- Use only environment-specific configuration changes between environments
- Implement proper cloud security best practices
- Ensure cost-effective resource provisioning

## Required Resources
- Cloud provider account (Azure, Google Cloud, or Oracle Cloud)
- GitHub Actions runner
- Cloud CLI tools (az, gcloud, or OCI CLI)
- Dapr installation in cloud Kubernetes

## Constitution Compliance
- Implements all requirements for Part C (Cloud Deployment) as specified in Section 9
- Ensures compliance with the Production Parity principle (Article V)
- Supports the Cloud-Native First principle (Article II)
- Implements GitHub Actions CI/CD as required in Section 9.3
- Enables Dapr integration in cloud environment as required in Section 7.1
- Supports event-driven architecture in cloud as required in Article III