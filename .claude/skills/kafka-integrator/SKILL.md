# Kafka Integration

## Skill Description
Manages Kafka infrastructure setup and integration with Dapr for the event-driven Todo application, ensuring all required Kafka topics and event flows are properly configured as mandated by the Phase V Constitution.

## Capabilities
- Set up Kafka infrastructure (local with Redpanda/Bitnami/Strimzi or cloud with Redpanda Cloud/Confluent/Aiven)
- Create and manage required Kafka topics: `task-events`, `reminders`, `task-updates`
- Configure Kafka connection parameters for Dapr pub/sub component
- Monitor event flow and throughput
- Implement event serialization/deserialization according to standardized schemas
- Troubleshoot Kafka-related issues in both local and cloud environments

## Constraints & Guidelines
- **NO MANUAL CODING**: Must follow the Spec → Plan → Tasks → Claude Code workflow
- **DAPR-FIRST**: All application code must use Dapr pub/sub, not direct Kafka SDKs
- Kafka infrastructure can be managed directly, but application integration must be through Dapr
- Follow the event schemas specified in Section 6.3 of the Constitution
- Ensure high availability and fault tolerance for event streams
- Maintain production parity between local and cloud Kafka configurations

## Required Resources
- Access to Kubernetes cluster (Minikube or cloud)
- Dapr installation and configuration
- Kafka infrastructure (self-hosted or cloud provider)

## Constitution Compliance
- Implements all required Kafka topics as specified in Section 6.2
- Ensures compliance with mandatory Kafka usage for reminder system, recurring tasks, audit logging, and real-time sync (Section 6.1)
- Supports Article III (Event-Driven Architecture)
- Enables Dapr pub/sub building block implementation (Section 7.1)
- Facilitates recurring tasks implementation (Section 5.2.1) through proper event streams