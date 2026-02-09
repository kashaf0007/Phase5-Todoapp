# Dapr Components Configuration

## Skill Description
Configures Dapr components for the event-driven Todo application, ensuring all services communicate through Dapr building blocks as mandated by the Phase V Constitution.

## Capabilities
- Configure Dapr pub/sub component for Kafka integration
- Set up Dapr state store for task and conversation persistence
- Configure Dapr service invocation for frontend-backend communication
- Implement Dapr secrets management for API keys and credentials
- Configure Dapr bindings for time-based reminder scheduling
- Set up Dapr actors if needed for advanced features

## Constraints & Guidelines
- **NO MANUAL CODING**: Must follow the Spec → Plan → Tasks → Claude Code workflow
- **DAPR-FIRST**: All infrastructure integrations must use Dapr building blocks, not direct SDKs
- Follow the required Dapr building blocks as specified in Section 7.1 of the Constitution
- Use Dapr Jobs API for scheduling as required in Section 7.2
- Ensure all configurations maintain production parity between local and cloud environments
- Implement proper security configurations for Dapr components

## Required Resources
- Dapr installation and initialization
- Access to Kafka infrastructure
- Kubernetes cluster (Minikube or cloud)
- Secret management system

## Constitution Compliance
- Implements all required Dapr building blocks from Section 7.1
- Uses Dapr Jobs API for scheduling as specified in Section 7.2
- Supports Article IV (Loose Coupling via Dapr)
- Maintains Article V (Production Parity) between environments
- Enables Article III (Event-Driven Architecture) through pub/sub