# Implementation Plan: Event-Driven Task Management System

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
