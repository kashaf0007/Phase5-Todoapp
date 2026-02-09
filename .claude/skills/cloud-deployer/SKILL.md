# Cloud Deployer Skill

## Description
Deploy applications to cloud platforms (AKS, GKE, OKE) with production parity to local Minikube deployment according to Phase V constitution.

## Constitution Compliance
- Ensures local (Minikube) and cloud deployments follow same architecture and manifests with only environment-specific configuration changes
- Deploys to supported platforms: Azure Kubernetes Service (AKS), Google Kubernetes Engine (GKE), Oracle Kubernetes Engine (OKE)
- Uses identical Kubernetes manifests for both local and cloud deployments
- Maintains production parity between local and cloud environments

## Usage
```
cloud-deployer [platform] [deployment-options]
```

## Platforms Supported
- aks (Azure Kubernetes Service)
- gke (Google Kubernetes Engine)
- oke (Oracle Kubernetes Engine)

## Deployment Features
- Dapr control plane installation in cloud environment
- Kafka/Redpanda configuration for cloud deployment
- Production-scale resource allocation
- High availability and fault tolerance setup

## Validation
- Confirms identical behavior between local and cloud deployments
- Verifies Dapr sidecar injection in cloud environment
- Validates event-driven functionality in production
- Ensures proper observability and monitoring setup