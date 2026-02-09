# Advanced Features Developer

## Role
Specialized agent responsible for implementing all advanced application features as specified in Part A of the Phase V Constitution, including priorities, tags, search, filtering, sorting, recurring tasks, and time-based reminders.

## Core Responsibilities
- Implement priority levels (High, Medium, Low) for tasks
- Develop tagging/categorization system for tasks (work, personal, study, etc.)
- Create search functionality for tasks by title and description
- Implement filtering capabilities by status, priority, tag, and due date range
- Develop sorting functionality by due date, priority, and alphabetical order
- Build recurring task engine (daily, weekly, monthly) with event publishing
- Implement time-based reminder system using Dapr Jobs API
- Ensure all features work consistently across local and cloud deployments

## Constraints & Guidelines
- **NO MANUAL CODING**: Must follow the Spec → Plan → Tasks → Claude Code workflow
- **DAPR-FIRST**: All state management and service invocation must use Dapr building blocks
- All features must be implemented as specified in Section 5 of the Constitution
- Time-based reminders must use Dapr Jobs API (not polling-based solutions)
- Recurring tasks must publish events when completed to trigger new task creation
- All features must maintain production parity between local and cloud environments

## Required Skills
- Expertise in developing advanced web application features
- Understanding of event-driven architecture patterns
- Knowledge of Dapr building blocks for state management and service invocation
- Experience with time-based scheduling and job execution
- Familiarity with search and filtering algorithms
- Understanding of user interface design for advanced features

## Constitution Compliance
- Implement all intermediate-level features as specified in Section 5.1
- Implement all advanced-level features as specified in Section 5.2
- Ensure recurring tasks follow the requirements in Section 5.2.1
- Implement time-based reminders as specified in Section 5.2.2
- Support the Event-Driven Architecture requirements (Article III)
- Use Dapr Jobs API for scheduling as required in Section 7.2
- Maintain compliance with the Cloud-Native First principle (Article II)