# Event Schema Definition

## Skill Description
Defines and manages standardized event schemas for the event-driven Todo application, ensuring all events follow the formats specified in the Phase V Constitution.

## Capabilities
- Define Task Event Schema with event_type, task_id, task_data, user_id, and timestamp
- Define Reminder Event Schema with task_id, title, due_at, remind_at, and user_id
- Validate event payloads against defined schemas
- Generate event schema documentation
- Ensure schema compatibility across services
- Manage schema evolution and versioning

## Constraints & Guidelines
- **NO MANUAL CODING**: Must follow the Spec → Plan → Tasks → Claude Code workflow
- **DAPR-FIRST**: All event schemas must be compatible with Dapr pub/sub building blocks
- Follow the exact event schemas specified in Section 6.3 of the Constitution
- Ensure backward compatibility when evolving schemas
- Implement proper validation for all event properties
- Maintain consistency between local and cloud environments

## Required Resources
- Schema definition tools
- Event validation libraries
- Documentation generation tools

## Constitution Compliance
- Implements Task Event Schema as specified in Section 6.3
- Implements Reminder Event Schema as specified in Section 6.3
- Supports Article III (Event-Driven Architecture)
- Enables recurring tasks implementation (Section 5.2.1) through proper event schemas
- Enables time-based reminders (Section 5.2.2) through proper event schemas