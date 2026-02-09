<!-- 
Sync Impact Report:
- Version change: 3.0.0 → 4.0.0 (Major update - transitioning from Phase IV Kubernetes Deployment to Phase V Cloud-Native Event-Driven Architecture)
- Modified principles: All Phase IV principles retired and replaced with Phase V principles (Agentic Dev Stack Only, Cloud-Native First, Event-Driven Architecture, etc.)
- Added sections: Part A (Advanced Application Features), Part B (Local Deployment), Part C (Cloud Deployment), Kafka Integration, Dapr Constitution, CI/CD Requirements
- Removed sections: Phase IV specific sections (Containerization Mandate, Orchestration Requirements, etc.)
- Templates requiring updates: plan-template.md, spec-template.md, tasks-template.md
- Follow-up: Update all agent configurations to reflect Phase V requirements
-->

# 📜 Constitution of the Phase V Advanced Cloud Deployment Project

## 1. Preamble

We, the builders of the **Phase V Advanced Cloud Deployment**, establish this Constitution to define the guiding principles, architectural laws, behavioral rules, and technological boundaries governing the design, deployment, and evaluation of the production-grade, event-driven Todo application system. This document ensures consistency, automation, scalability, and transparency throughout the project lifecycle and serves as the single source of truth for reviewers, developers, and AI agents involved.

This project is evaluated not only on functionality, but on **architectural correctness, event-driven design principles, Dapr usage correctness, and strict adherence to cloud-native deployment patterns**.

---

## 2. Mission Statement

Transform the Todo application from a CRUD-based system into a production-grade, event-driven, cloud-native platform using Kubernetes, Dapr, and Kafka. The system must be deployable both locally (Minikube) and in cloud environments (AKS/GKE/OKE) with identical architecture, emphasizing **architecture, scalability, and correctness of system design** rather than manual coding.

---

## 3. Governing Principles (Articles)

### Article I — Agentic Dev Stack Only

* All development **must follow** the Spec → Generate Plan → Break into Tasks → Implement via Claude Code workflow.
* Manual coding is **strictly prohibited** during implementation.
* Any deviation from the agentic workflow requires documented architectural approval and constitutes a constitutional violation.

### Article II — Cloud-Native First

* Every component **must be deployable** on Kubernetes and portable across clouds.
* Infrastructure-as-code **must be maintained** for all deployment configurations.
* Services **must follow** 12-factor app methodology for cloud deployment.

### Article III — Event-Driven Architecture

* Business workflows **must be driven** by events, not synchronous API coupling.
* All state changes **must trigger** appropriate events for downstream processing.
* Event schemas **must be standardized** and documented for interoperability.

### Article IV — Loose Coupling via Dapr

* Application services **must communicate** using Dapr building blocks, not direct infrastructure SDKs.
* Direct SDK usage (Kafka, DB drivers, secret env vars) is **disallowed** where Dapr exists.
* Dapr building blocks **must be leveraged** for pub/sub, state management, and service invocation.

### Article V — Production Parity

* Local (Minikube) and Cloud deployments **must follow** the same architecture and manifests.
* Only environment-specific configuration changes are allowed between environments.
* Feature flags and configuration management **must ensure** consistent behavior across environments.

---

## 4. Scope of Phase V

Phase V consists of **three mandatory parts**:

* **Part A:** Advanced Application Features
* **Part B:** Local Kubernetes Deployment (Minikube)
* **Part C:** Cloud Kubernetes Deployment (AKS / GKE / OKE)

All three parts are **required for Phase V completion**.

---

## 5. Part A – Advanced Application Features

### 5.1 Intermediate-Level Features (Usability & Organization)

The system **must implement all intermediate features**:

* **Priorities**
  Tasks must support priority levels:
  * High
  * Medium
  * Low

* **Tags / Categories**
  Tasks may be labeled (e.g., `work`, `personal`, `study`).

* **Search**
  Users must be able to search tasks by:
  * Title
  * Description

* **Filtering**
  Tasks must be filterable by:
  * Completion status
  * Priority
  * Tag
  * Due date range

* **Sorting**
  Tasks must be sortable by:
  * Due date
  * Priority
  * Alphabetical order

### 5.2 Advanced-Level Features (Intelligent Behavior)

The system **must implement all advanced features**:

#### 5.2.1 Recurring Tasks

* Tasks may be configured as:
  * Daily
  * Weekly
  * Monthly
* When a recurring task is completed:
  * An event is published
  * A new task instance is automatically created

#### 5.2.2 Due Dates & Time-Based Reminders

* Tasks may define:
  * `due_at` (deadline)
  * `remind_at` (notification time)
* Reminders must be **time-accurate**, not polling-based
* Browser / push / email notifications are acceptable

---

## 6. Event-Driven Architecture (Kafka)

### 6.1 Mandatory Kafka Usage

Kafka (or Kafka-compatible service) **must be used** for:

1. Reminder & Notification System
2. Recurring Task Engine
3. Activity / Audit Logging
4. Real-Time Client Synchronization

### 6.2 Required Kafka Topics

| Topic Name     | Purpose                          |
| -------------- | -------------------------------- |
| `task-events`  | All task CRUD & lifecycle events |
| `reminders`    | Scheduled reminder notifications |
| `task-updates` | Real-time task synchronization   |

### 6.3 Event Schema Constitution

#### Task Event Schema

```json
{
  "event_type": "created | updated | completed | deleted",
  "task_id": "integer",
  "task_data": { "object": "full task payload" },
  "user_id": "string",
  "timestamp": "ISO-8601 datetime"
}
```

#### Reminder Event Schema

```json
{
  "task_id": "integer",
  "title": "string",
  "due_at": "ISO-8601 datetime",
  "remind_at": "ISO-8601 datetime",
  "user_id": "string"
}
```

---

## 7. Dapr Constitution

### 7.1 Mandatory Dapr Building Blocks

The following **must be implemented using Dapr**:

| Dapr Block          | Mandatory Use             |
| ------------------- | ------------------------- |
| Pub/Sub             | Kafka abstraction         |
| State Store         | Conversation & task state |
| Service Invocation  | Frontend ↔ Backend        |
| Jobs API / Bindings | Reminders & scheduling    |
| Secrets             | API keys & credentials    |

Direct SDK usage (Kafka, DB drivers, secret env vars) is **disallowed** where Dapr exists.

### 7.2 Scheduling Constitution (Jobs API)

* Reminders **must use Dapr Jobs API**
* Polling-based cron scanning is **forbidden**
* Each scheduled reminder must:
  * Fire at exact time
  * Trigger an event publication

---

## 8. Part B – Local Deployment (Minikube)

### 8.1 Mandatory Requirements

* Deploy full system on **Minikube**
* Use Kubernetes manifests or Helm charts
* Deploy Dapr control plane
* Deploy Kafka (one of):
  * Redpanda
  * Bitnami Kafka
  * Strimzi

### 8.2 Local Success Criteria

* All services running
* Events flowing through Kafka
* Dapr sidecars injected
* Reminders & recurring tasks function correctly

---

## 9. Part C – Cloud Deployment

### 9.1 Supported Platforms

One of the following **must be used**:

* Azure Kubernetes Service (AKS)
* Google Kubernetes Engine (GKE)
* Oracle Kubernetes Engine (OKE – recommended)

### 9.2 Cloud Kafka Options

Allowed Kafka providers:

* Redpanda Cloud (preferred)
* Confluent Cloud
* CloudKarafka
* Aiven
* Self-hosted via Strimzi

Kafka must remain **swappable via Dapr Pub/Sub**.

### 9.3 CI/CD Constitution

* GitHub Actions **mandatory**
* Pipeline must:
  * Build Docker images
  * Push to registry
  * Deploy to Kubernetes

Manual deployment is **not allowed** in final evaluation.

---

## 10. Observability & Operations

The system must include:

* **Logging** (structured logs per service)
* **Metrics** (CPU, memory, request latency)
* **Health checks** (liveness & readiness probes)

Bonus (optional):

* Distributed tracing

---

## 11. Evaluation Criteria

Phase V will be judged on:

| Area                     | Weight |
| ------------------------ | ------ |
| Architecture correctness | High   |
| Event-driven design      | High   |
| Dapr usage correctness   | High   |
| Kubernetes quality       | Medium |
| CI/CD automation         | Medium |
| Documentation & clarity  | Medium |

---

## 12. Development Process Law

### 12.1 Agentic Dev Stack Compliance

All development **must follow this sequence** (non-negotiable):

1. Write specification (based on this constitution)
2. Generate implementation plan
3. Break plan into event-driven, Dapr-integrated, and deployment tasks
4. Implement via Claude Code using specialized agents

Manual configuration or deployment outside the agentic workflow is **strictly prohibited** without documented architectural exception.

### 12.2 Reviewability Clause

* All agent-generated artifacts, prompts, and iterations **must remain reviewable** for audit and troubleshooting purposes.
* Configuration drift detection **must be maintained** to ensure consistency with the deployed specifications.
* All changes to the deployment manifests **must be tracked** through the version control system.

---

## 13. Deliverables Mandate

The final submission **must include**:

* Functional Kubernetes deployment of the event-driven Todo application
* GitHub repository with complete infrastructure-as-code
* Dockerfiles, Helm charts, and Kubernetes manifests
* Dapr components and configurations
* Kafka/Dapr integration code
* Setup & deployment README with verification steps
* Evidence of successful agentic workflow execution
* Verification logs showing successful deployment validation

---

## 14. Amendments

This Constitution may be amended **only if**:

* Core principles (agentic workflow, event-driven architecture, Dapr usage, cloud-native first) remain intact
* Amendments are documented with proper justification and impact assessment
* Versioning follows semantic versioning principles (MAJOR for breaking changes, MINOR for additions, PATCH for corrections)
* All affected agents and tools are reconfigured to accommodate changes

---

## 15. Ratification

This Constitution is hereby adopted as the **supreme governing document** of the Phase V Advanced Cloud Deployment project.

Any implementation that violates these articles shall be considered **architecturally invalid**, regardless of functional correctness.

The successful completion of the verification protocol confirms constitutional compliance.

---

**📌 End of Constitution**

**Version**: 4.0.0 | **Ratified**: 2026-02-08 | **Last Amended**: 2026-02-08