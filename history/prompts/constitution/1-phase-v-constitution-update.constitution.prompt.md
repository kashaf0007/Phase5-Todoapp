---
id: 1
title: "Phase V Constitution Update"
stage: constitution
date_iso: 2026-02-08
surface: agent
model: Qwen
feature: "Phase V Advanced Cloud Deployment"
branch: "main"
user: "Kashaf Aman"
command: "/sp.constitution"
labels: ["constitution", "phase-v", "cloud-deployment", "kafka", "dapr"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - ".specify/memory/constitution.md"
tests_yaml: []
outcome: "Successfully updated the project constitution from Phase IV to Phase V, focusing on cloud-native, event-driven architecture with Kafka and Dapr."
evaluation: "Constitution file properly updated with all required sections for Phase V, including governing principles, scope, advanced features, Kafka integration, Dapr requirements, deployment specifications, and evaluation criteria."
---

# Constitution Update: Phase V Advanced Cloud Deployment

## Prompt Text

```
/sp.constitution # Phase V Constitution – Advanced Cloud Deployment

## Project Title

**Advanced Cloud Deployment**

---

## 1. Purpose & Vision

This constitution defines the **scope, architecture, rules, and evaluation criteria** for **Phase V** of the Todo Full‑Stack Web Application with Chatbot.

The goal of Phase V is to **transform the Todo app from a CRUD-based system into a production‑grade, event‑driven, cloud‑native platform** using:

* Kubernetes
* Dapr (Distributed Application Runtime)
* Kafka (or Kafka‑compatible systems)
* CI/CD automation
* Observability & monitoring

This phase emphasizes **architecture, scalability, and correctness of system design**, not manual coding.

---

## 2. Governing Principles

1. **Agentic Dev Stack Only**
   All development must follow:

   > Write Spec → Generate Plan → Break into Tasks → Implement via Claude Code
   > Manual coding is **strictly prohibited**.

2. **Cloud‑Native First**
   Every component must be deployable on Kubernetes and portable across clouds.

3. **Event‑Driven Architecture**
   Business workflows must be driven by **events**, not synchronous API coupling.

4. **Loose Coupling via Dapr**
   Application services must communicate using **Dapr building blocks**, not direct infrastructure SDKs.

5. **Production Parity**
   Local (Minikube) and Cloud deployments must follow the **same architecture and manifests**, with only environment-specific configuration changes.

---

## 3. Scope of Phase V

Phase V consists of **three mandatory parts**:

* **Part A:** Advanced Application Features
* **Part B:** Local Kubernetes Deployment (Minikube)
* **Part C:** Cloud Kubernetes Deployment (AKS / GKE / OKE)

All three parts are **required for Phase V completion**.

---

## 4. Part A – Advanced Application Features

### 4.1 Intermediate‑Level Features (Usability & Organization)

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

---

### 4.2 Advanced‑Level Features (Intelligent Behavior)

The system **must implement all advanced features**:

#### 4.2.1 Recurring Tasks

* Tasks may be configured as:

  * Daily
  * Weekly
  * Monthly
* When a recurring task is completed:

  * An event is published
  * A new task instance is automatically created

#### 4.2.2 Due Dates & Time‑Based Reminders

* Tasks may define:

  * `due_at` (deadline)
  * `remind_at` (notification time)
* Reminders must be **time‑accurate**, not polling‑based
* Browser / push / email notifications are acceptable

---

## 5. Event‑Driven Architecture (Kafka)

### 5.1 Mandatory Kafka Usage

Kafka (or Kafka‑compatible service) **must be used** for:

1. Reminder & Notification System
2. Recurring Task Engine
3. Activity / Audit Logging
4. Real‑Time Client Synchronization

---

### 5.2 Required Kafka Topics

| Topic Name     | Purpose                          |
| -------------- | -------------------------------- |
| `task-events`  | All task CRUD & lifecycle events |
| `reminders`    | Scheduled reminder notifications |
| `task-updates` | Real‑time task synchronization   |

---

### 5.3 Event Schema Constitution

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

## 6. Dapr Constitution

### 6.1 Mandatory Dapr Building Blocks

The following **must be implemented using Dapr**:

| Dapr Block          | Mandatory Use             |
| ------------------- | ------------------------- |
| Pub/Sub             | Kafka abstraction         |
| State Store         | Conversation & task state |
| Service Invocation  | Frontend ↔ Backend        |
| Jobs API / Bindings | Reminders & scheduling    |
| Secrets             | API keys & credentials    |

Direct SDK usage (Kafka, DB drivers, secret env vars) is **disallowed** where Dapr exists.

---

### 6.2 Scheduling Constitution (Jobs API)

* Reminders **must use Dapr Jobs API**
* Polling‑based cron scanning is **forbidden**
* Each scheduled reminder must:

  * Fire at exact time
  * Trigger an event publication

---

## 7. Part B – Local Deployment (Minikube)

### 7.1 Mandatory Requirements

* Deploy full system on **Minikube**
* Use Kubernetes manifests or Helm charts
* Deploy Dapr control plane
* Deploy Kafka (one of):

  * Redpanda
  * Bitnami Kafka
  * Strimzi

### 7.2 Local Success Criteria

* All services running
* Events flowing through Kafka
* Dapr sidecars injected
* Reminders & recurring tasks function correctly

---

## 8. Part C – Cloud Deployment

### 8.1 Supported Platforms

One of the following **must be used**:

* Azure Kubernetes Service (AKS)
* Google Kubernetes Engine (GKE)
* Oracle Kubernetes Engine (OKE – recommended)

---

### 8.2 Cloud Kafka Options

Allowed Kafka providers:

* Redpanda Cloud (preferred)
* Confluent Cloud
* CloudKarafka
* Aiven
* Self‑hosted via Strimzi

Kafka must remain **swappable via Dapr Pub/Sub**.

---

### 8.3 CI/CD Constitution

* GitHub Actions **mandatory**
* Pipeline must:

  * Build Docker images
  * Push to registry
  * Deploy to Kubernetes

Manual deployment is **not allowed** in final evaluation.

---

## 9. Observability & Operations

The system must include:

* **Logging** (structured logs per service)
* **Metrics** (CPU, memory, request latency)
* **Health checks** (liveness & readiness probes)

Bonus (optional):

* Distributed tracing

---

## 10. Evaluation Criteria

Phase V will be judged on:

| Area                     | Weight |
| ------------------------ | ------ |
| Architecture correctness | High   |
| Event‑driven design      | High   |
| Dapr usage correctness   | High   |
| Kubernetes quality       | Medium |
| CI/CD automation         | Medium |
| Documentation & clarity  | Medium |

---

## 11. Final Declaration

By completing Phase V under this constitution, the Todo application is no longer a demo project but a **production‑ready, cloud‑native, event‑driven system** aligned with real‑world microservices architecture.

**Phase V represents mastery of modern backend & cloud engineering fundamentals.**

---

*End of Constitution*
```

## Response Text

Updated the project constitution file to reflect Phase V requirements, transforming the Todo application into a production-grade, event-driven, cloud-native platform using Kubernetes, Dapr, and Kafka. The new constitution includes all required sections: governing principles, scope definition with three mandatory parts (A: Advanced Features, B: Local Deployment, C: Cloud Deployment), Kafka integration requirements, Dapr building blocks specifications, and evaluation criteria. The version was updated from 3.0.0 to 4.0.0 to reflect the major transition from Phase IV Kubernetes Deployment to Phase V Cloud-Native Event-Driven Architecture.