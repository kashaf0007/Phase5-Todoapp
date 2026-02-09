# Data Model: Event-Driven Task Management System

## Overview
This document defines the data model for the event-driven task management system, including entities, fields, relationships, and validation rules.

## Entities

### Task
Represents a user's task with enhanced metadata capabilities.

**Fields**:
- `id` (Integer, Primary Key, Auto-increment) - Unique identifier for the task
- `title` (String, NOT NULL) - Title of the task
- `description` (Text, NULL) - Detailed description of the task
- `status` (String, NOT NULL, Default: 'pending') - Status of the task (pending, in_progress, completed)
- `priority` (String, NOT NULL, Default: 'medium') - Priority level (high, medium, low)
- `tags` (JSON/ARRAY, NULL) - Array of tags associated with the task
- `due_at` (DateTime, NULL) - Date and time when the task is due
- `remind_at` (DateTime, NULL) - Date and time when the user wants to be reminded
- `user_id` (String, NOT NULL) - Identifier of the user who owns the task
- `is_recurring` (Boolean, NOT NULL, Default: false) - Flag indicating if the task recurs
- `recurrence_pattern` (String, NULL) - Pattern for recurrence (daily, weekly, monthly)
- `created_at` (DateTime, NOT NULL) - Timestamp when the task was created
- `updated_at` (DateTime, NOT NULL) - Timestamp when the task was last updated
- `completed_at` (DateTime, NULL) - Timestamp when the task was completed

**Validation Rules**:
- `title` must be between 1 and 255 characters
- `priority` must be one of 'high', 'medium', 'low'
- `status` must be one of 'pending', 'in_progress', 'completed'
- `remind_at` must be in the future if set
- `due_at` must be in the future if set
- `remind_at` must be before `due_at` if both are set
- `user_id` must not be empty

### RecurringTaskPattern
Defines the recurrence rules for a task (daily, weekly, monthly) and any exceptions.

**Fields**:
- `id` (Integer, Primary Key, Auto-increment) - Unique identifier for the pattern
- `task_id` (Integer, NOT NULL, Foreign Key to Task.id) - Reference to the original task
- `pattern_type` (String, NOT NULL) - Type of recurrence (daily, weekly, monthly)
- `interval` (Integer, NOT NULL, Default: 1) - Interval for recurrence (every N days/weeks/months)
- `ends_on` (DateTime, NULL) - Date when the recurrence should end
- `occurrences` (Integer, NULL) - Number of occurrences before stopping
- `exceptions` (JSON, NULL) - Specific dates when the recurrence should not happen
- `created_at` (DateTime, NOT NULL) - Timestamp when the pattern was created
- `updated_at` (DateTime, NOT NULL) - Timestamp when the pattern was last updated

**Validation Rules**:
- `pattern_type` must be one of 'daily', 'weekly', 'monthly'
- `interval` must be greater than 0
- Either `ends_on` or `occurrences` must be set, but not both
- `exceptions` must be a valid JSON array of dates

### Reminder
Contains the relationship between a task and a specific time when the user should be notified.

**Fields**:
- `id` (Integer, Primary Key, Auto-increment) - Unique identifier for the reminder
- `task_id` (Integer, NOT NULL, Foreign Key to Task.id) - Reference to the task
- `user_id` (String, NOT NULL) - Identifier of the user who owns the task
- `scheduled_time` (DateTime, NOT NULL) - Time when the reminder should be sent
- `sent` (Boolean, NOT NULL, Default: false) - Flag indicating if the reminder was sent
- `sent_at` (DateTime, NULL) - Timestamp when the reminder was actually sent
- `created_at` (DateTime, NOT NULL) - Timestamp when the reminder was created
- `updated_at` (DateTime, NOT NULL) - Timestamp when the reminder was last updated

**Validation Rules**:
- `scheduled_time` must be in the future
- `user_id` must not be empty
- `sent_at` must be after `scheduled_time` if the reminder was sent

### User
Represents the system user who owns tasks and receives notifications.

**Fields**:
- `id` (String, Primary Key) - Unique identifier for the user
- `email` (String, NOT NULL) - Email address of the user
- `preferences` (JSON, NULL) - User preferences for notifications and reminders
- `timezone` (String, NOT NULL, Default: 'UTC') - User's timezone for scheduling
- `created_at` (DateTime, NOT NULL) - Timestamp when the user was created
- `updated_at` (DateTime, NOT NULL) - Timestamp when the user was last updated

**Validation Rules**:
- `email` must be a valid email address
- `timezone` must be a valid IANA timezone identifier

### TaskEvent
Represents events related to tasks (creation, completion, update) that trigger automated behaviors.

**Fields**:
- `id` (Integer, Primary Key, Auto-increment) - Unique identifier for the event
- `event_type` (String, NOT NULL) - Type of event (created, updated, completed, deleted)
- `task_id` (Integer, NOT NULL) - Reference to the task
- `task_data` (JSON, NOT NULL) - Full task payload at the time of the event
- `user_id` (String, NOT NULL) - Identifier of the user who owns the task
- `timestamp` (DateTime, NOT NULL) - Time when the event occurred
- `processed` (Boolean, NOT NULL, Default: false) - Flag indicating if the event was processed
- `processed_at` (DateTime, NULL) - Timestamp when the event was processed

**Validation Rules**:
- `event_type` must be one of 'created', 'updated', 'completed', 'deleted'
- `user_id` must not be empty
- `timestamp` must follow ISO-8601 format

### Tag
Represents a category or label that can be applied to tasks for organization and filtering.

**Fields**:
- `id` (Integer, Primary Key, Auto-increment) - Unique identifier for the tag
- `name` (String, NOT NULL) - Name of the tag
- `color` (String, NULL) - Color code for the tag (hex format)
- `user_id` (String, NOT NULL) - Identifier of the user who owns the tag
- `created_at` (DateTime, NOT NULL) - Timestamp when the tag was created
- `updated_at` (DateTime, NOT NULL) - Timestamp when the tag was last updated

**Validation Rules**:
- `name` must be between 1 and 50 characters
- `color` must be a valid hex color code if provided
- `user_id` must not be empty

## Relationships

### Task to RecurringTaskPattern
- One-to-One (optional): A task may have one recurring pattern
- Foreign Key: `Task.id` references `RecurringTaskPattern.task_id`

### Task to Reminder
- One-to-Many: A task may have multiple reminders
- Foreign Key: `Reminder.task_id` references `Task.id`

### Task to User
- Many-to-One: Multiple tasks belong to one user
- Foreign Key: `Task.user_id` references `User.id`

### Reminder to User
- Many-to-One: Multiple reminders belong to one user
- Foreign Key: `Reminder.user_id` references `User.id`

### Task to Tag
- Many-to-Many: Tasks can have multiple tags, and tags can be applied to multiple tasks
- Junction table: `task_tags` with `task_id` and `tag_id` foreign keys

### TaskEvent to Task
- Many-to-One: Multiple events can relate to one task
- Foreign Key: `TaskEvent.task_id` references `Task.id`

### Tag to User
- Many-to-One: Multiple tags belong to one user
- Foreign Key: `Tag.user_id` references `User.id`

## State Transitions

### Task Status Transitions
- `pending` → `in_progress`: When user starts working on the task
- `in_progress` → `completed`: When user marks the task as completed
- `completed` → `pending`: When user reopens the task (optional)
- `pending` → `completed`: Direct transition when task is completed immediately

### Reminder Lifecycle
- `created` → `sent`: When reminder is delivered to the user
- `sent` → `acknowledged`: When user acknowledges the reminder (optional)

## Indexes

### Task Table
- Index on `(user_id, status)` for efficient user task filtering
- Index on `(user_id, priority)` for priority-based queries
- Index on `(user_id, due_at)` for due date queries
- Index on `(user_id, created_at DESC)` for chronological ordering
- Index on `completed_at` for completion tracking

### Reminder Table
- Index on `(user_id, scheduled_time)` for user reminder queries
- Index on `(scheduled_time, sent)` for scheduling queries
- Index on `task_id` for task-related reminder queries

### Tag Table
- Index on `(user_id, name)` for user tag queries
- Index on `name` for global tag queries

### TaskEvent Table
- Index on `(task_id, timestamp)` for task event queries
- Index on `(user_id, timestamp)` for user event queries
- Index on `processed` for processing queries