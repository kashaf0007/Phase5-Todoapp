# Kubernetes Deployment

## Skill Description
Deploys the event-driven Todo application to Kubernetes clusters with identical architecture for both local (Minikube) and cloud environments, ensuring production parity as mandated by the Phase V Constitution.

## Capabilities
- Generate Kubernetes manifests or Helm charts for all services
- Deploy Dapr control plane to Kubernetes clusters
- Deploy Kafka infrastructure (Redpanda/Bitnami/Strimzi) to Kubernetes
- Deploy application services (frontend, backend, database) with proper configurations
- Configure Dapr sidecar injection for all application services
- Set up service discovery and networking
- Configure resource requests and limits for production readiness
- Implement health checks and readiness probes
- Monitor deployment status and troubleshoot issues

## Constraints & Guidelines
- **NO MANUAL CODING**: Must follow the Spec → Plan → Tasks → Claude Code workflow
- **DAPR-FIRST**: All services must use Dapr building blocks as specified in Section 7.1
- Maintain identical architecture between local and cloud deployments (Article V - Production Parity)
- Use only environment-specific configuration changes between environments
- Implement proper security contexts and network policies
- Ensure all required components are deployed consistently

## Required Resources
- Kubernetes cluster (Minikube for local or cloud provider)
- Dapr installation in Kubernetes
- Helm (if using Helm charts)
- kubectl access

## Constitution Compliance
- Implements all requirements for Part B (Local Deployment) as specified in Section 8
- Implements all requirements for Part C (Cloud Deployment) as specified in Section 9
- Ensures compliance with the Production Parity principle (Article V)
- Supports the Cloud-Native First principle (Article II)
- Ensures all services follow 12-factor app methodology
- Enables Dapr integration as required in Section 7.1