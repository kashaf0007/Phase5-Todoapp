---
id: 2
title: event-driven-tasks
stage: plan
date_iso: 2026-02-08
surface: agent
model: Qwen
feature: event-driven-tasks
branch: 007-event-driven-tasks
user: Kashaf Aman
command: sp.plan
labels:
  - event-driven
  - tasks
  - dapr
  - kafka
  - recurring
  - reminders
links:
  spec: specs/007-event-driven-tasks/spec.md
  ticket: null
  adr: null
  pr: null
files_yaml:
  - specs/007-event-driven-tasks/plan.md
  - specs/007-event-driven-tasks/research.md
  - specs/007-event-driven-tasks/data-model.md
  - specs/007-event-driven-tasks/quickstart.md
  - specs/007-event-driven-tasks/contracts/task-api-openapi.yaml
  - specs/007-event-driven-tasks/contracts/task-event-schema.json
  - specs/007-event-driven-tasks/contracts/reminder-event-schema.json
tests_yaml: []
prompt_text: "/sp.plan 📋 Phase V Execution Plan: Advanced Feature Implementation
Phase 1: Event & Schema Architecture
Primary Agent: .claude/agents/event-driven-architect Assigned Skill: event-schema-definer

Task 1.1: Define the Task Event Schema for the task-events topic to handle created, updated, completed, and deleted events.

Task 1.2: Define the Reminder Event Schema for the reminders topic, ensuring it includes task_id, remind_at, and user_id.

Task 1.3: Update the database schema to include priority (High, Medium, Low), tags (JSON array), due_at, and remind_at fields.

Phase 2: Dapr & Kafka Infrastructure Setup
Primary Agent: .claude/agents/dapr-integration-specialist Assigned Skill: dapr-components-configurator, kafka-integrator

Task 2.1: Configure the Dapr Pub/Sub component to use Kafka as the underlying message broker for all task and reminder topics.

Task 2.2: Implement the Dapr Jobs API or Bindings for time-accurate reminders to replace any legacy polling logic.

Task 2.3: Configure the Dapr State Store for persistence of conversation and task state as required by the constitution.

Phase 3: Intermediate Features (Usability & Organization)
Primary Agent: .claude/agents/advanced-features-developer Assigned Skill: advanced-feature-implementer

Task 3.1: Implement backend logic for Priorities and Tags/Categories (e.g., work, personal).

Task 3.2: Develop the Search & Filtering engine to allow users to query tasks by title, description, completion status, and priority.

Task 3.3: Implement Sorting logic based on due date, priority, and alphabetical order.

Phase 4: Advanced Features (Intelligent Behavior)
Primary Agent: .claude/agents/advanced-features-engineer Assigned Skill: advanced-feature-implementer

Task 4.1: Build the Recurring Task Engine that publishes an event upon completion to automatically create the next instance (Daily, Weekly, Monthly).

Task 4.2: Integrate the Reminder System with the Dapr Jobs API to ensure notifications fire at the exact remind_at time.

Task 4.3: Implement the Activity/Audit Logging subscriber to record all lifecycle events flowing through Kafka."
response_text: "# Implementation Plan: Event-Driven Task Management System

**Branch**: `007-event-driven-tasks` | **Date**: 2026-02-08 | **Spec**: [link to spec.md](spec.md)
**Input**: Feature specification from `/specs/007-event-driven-tasks/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of an event-driven task management system that extends the existing Todo application with advanced features including task metadata (priorities, tags, due dates, reminders), automated recurring tasks, and time-based notifications. The system will utilize Dapr for service abstraction and Kafka for message persistence, following an event-driven architecture pattern.

## Technical Context

**Language/Version**: Python 3.11 (existing project baseline)
**Primary Dependencies**: FastAPI, Dapr SDK for Python, SQLAlchemy, Kafka Python client
**Storage**: PostgreSQL (existing NeonDB), Dapr State Store
**Testing**: pytest, with contract and integration tests for event-driven flows
**Target Platform**: Kubernetes (local via Minikube, cloud via AKS/GKE/OKE)
**Project Type**: Web application (existing backend + frontend architecture)
**Performance Goals**: Handle 10,000 concurrent users, process events with <1 minute delay, response time <1 second for API calls
**Constraints**: Must follow event-driven architecture, use Dapr for all infrastructure abstractions, avoid polling mechanisms
**Scale/Scope**: Support 10,000 concurrent users, handle millions of task events, maintain 99.9% uptime for reminder system

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

* **Article I (Agentic Dev Stack Only)**: ✅ Compliant - Following Spec → Plan → Tasks → Implement workflow
* **Article II (Cloud-Native First)**: ✅ Compliant - Targeting Kubernetes deployment
* **Article III (Event-Driven Architecture)**: ✅ Compliant - Using Kafka for all task events and reminders
* **Article IV (Loose Coupling via Dapr)**: ✅ Compliant - Using Dapr for pub/sub, state management, and service invocation
* **Article V (Production Parity)**: ✅ Compliant - Same architecture for local and cloud deployment

## Project Structure

### Documentation (this feature)

```text
specs/007-event-driven-tasks/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/
│   │   ├── task.py          # Extended task model with metadata
│   │   ├── recurring_task.py # Recurring task pattern model
│   │   └── reminder.py      # Reminder model
│   ├── services/
│   │   ├── task_service.py     # Task business logic
│   │   ├── recurring_service.py # Recurring task logic
│   │   ├── reminder_service.py  # Reminder scheduling logic
│   │   └── event_publisher.py   # Event publishing utilities
│   ├── api/
│   │   ├── v1/
│   │   │   ├── tasks.py       # Task endpoints
│   │   │   ├── recurring.py   # Recurring task endpoints
│   │   │   └── reminders.py   # Reminder endpoints
│   │   └── deps.py            # Dependency injection
│   ├── events/
│   │   ├── handlers/
│   │   │   ├── task_completed_handler.py  # Handle task completion events
│   │   │   └── reminder_handler.py        # Handle reminder events
│   │   └── schemas/           # Event schemas
│   └── main.py                # Application entry point
└── tests/
    ├── unit/
    ├── integration/
    └── contract/              # Contract tests for event schemas

frontend/
├── src/
│   ├── components/
│   │   ├── TaskForm.jsx      # Enhanced task form with metadata
│   │   ├── TaskList.jsx      # Task list with filtering/sorting
│   │   └── ReminderPanel.jsx # Reminder panel
│   ├── services/
│   │   ├── taskApi.js        # Task API client
│   │   └── daprClient.js     # Dapr service invocation
│   └── utils/
└── tests/

infrastructure/
├── dapr/
│   ├── components/
│   │   ├── pubsub.yaml       # Kafka pub/sub configuration
│   │   ├── statestore.yaml   # State store configuration
│   │   └── secrets.yaml      # Secret store configuration
│   └── configs/
│       └── config.yaml       # Dapr configuration
├── k8s/
│   ├── base/
│   ├── overlays/
│   │   ├── minikube/
│   │   └── cloud/
│   └── helm/
│       └── todo-app/
├── kafka/
│   └── topics/
│       ├── task-events.yaml
│       ├── reminders.yaml
│       └── task-updates.yaml
└── docker/
    ├── backend.Dockerfile
    └── docker-compose.yaml

.charts/
└── todo-app/                 # Helm chart for deployment
```

**Structure Decision**: Selected web application structure with backend and frontend separation. The backend will be extended with new models, services, and event handlers to support the advanced features. Infrastructure components will be added for Dapr and Kafka integration.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
"
outcome: Plan completed successfully with all required artifacts
evaluation: The plan meets all requirements and is ready for the next phase
---