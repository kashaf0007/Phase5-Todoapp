# Research Findings: Event-Driven Task Management System

## Overview
This document consolidates research findings for implementing the event-driven task management system with Dapr and Kafka integration.

## Decision: Task Event Schema Implementation
**Rationale**: Based on the constitution requirements, we need to implement a standardized event schema for task events that follows the defined JSON structure with ISO-8601 timestamps.

**Alternatives considered**:
- Using a simpler schema with fewer fields
- Implementing custom timestamp formats
- Skipping event schema standardization

**Decision**: Use the constitution-defined schema with event_type, task_id, task_data, user_id, and timestamp fields to ensure consistency across the system.

## Decision: Dapr Pub/Sub Component for Kafka
**Rationale**: The constitution mandates using Dapr for loose coupling, and Kafka is specified as the message broker. The Dapr Kafka pub/sub component provides the required abstraction layer.

**Alternatives considered**:
- Direct Kafka client integration without Dapr
- Using Redis Streams instead of Kafka
- Using RabbitMQ as an alternative

**Decision**: Implement Dapr Kafka pub/sub component as mandated by the constitution to maintain loose coupling.

## Decision: Dapr Jobs API for Reminders
**Rationale**: The constitution specifically requires using Dapr Jobs API for time-accurate reminders and forbids polling-based solutions.

**Alternatives considered**:
- Cron-based scheduler
- Database polling mechanism
- Third-party scheduling service

**Decision**: Use Dapr Jobs API to schedule and trigger reminders at exact times as required by the constitution.

## Decision: Database Schema Extension
**Rationale**: Need to extend the existing task model to include priority, tags, due_at, and remind_at fields as specified in the feature requirements.

**Alternatives considered**:
- Creating a separate metadata table linked to tasks
- Storing metadata in a serialized format in a single column
- Using JSON columns for flexible metadata storage

**Decision**: Extend the existing task table with dedicated columns for priority (enum), tags (JSON/ARRAY), due_at (datetime), and remind_at (datetime) to maintain query efficiency.

## Decision: Frontend Task Form Enhancement
**Rationale**: The frontend needs to be updated to support the new metadata fields for task creation and editing.

**Alternatives considered**:
- Separate forms for different metadata types
- Modal dialogs for metadata input
- Progressive disclosure of advanced options

**Decision**: Enhance the existing task form with additional fields for priority selection, tag input, due date picker, and reminder time selector to maintain UX consistency.

## Decision: Event Handling Architecture
**Rationale**: Need to implement subscribers for task events to handle recurring task creation and reminder triggering.

**Alternatives considered**:
- Polling the database for changes
- Using database triggers
- Implementing webhook-based notifications

**Decision**: Implement event-driven subscribers that listen to Kafka topics via Dapr pub/sub to handle task completion events and trigger recurring task creation and reminder scheduling.

## Technology Stack Alignment
- **Backend**: Python/FastAPI (existing) with Dapr SDK and Kafka integration
- **Frontend**: React (existing) with Dapr service invocation
- **Database**: PostgreSQL (existing) with schema extensions
- **Infrastructure**: Kubernetes with Dapr sidecars and Kafka cluster