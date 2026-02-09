# Tasks: Event-Driven Task Management System

**Feature**: Event-Driven Task Management System  
**Branch**: `007-event-driven-tasks`  
**Created**: 2026-02-08  
**Status**: Ready for Implementation  

## Implementation Strategy

This implementation follows an event-driven architecture using Dapr for service abstraction and Kafka for message persistence. The approach is to implement features incrementally by user story, with each story being independently testable. We begin with foundational components, then implement user stories in priority order (P1 first), followed by lower priority features.

**MVP Scope**: US1 (Enhanced Task Creation with Metadata) and US2 (Task Filtering and Sorting) form the minimum viable product that delivers core value.

**Parallel Execution Opportunities**: Backend models/services can be developed in parallel with frontend components. Event handlers can be developed alongside API endpoints.

## Dependencies

- **US2 depends on US1**: Filtering and sorting require enhanced task metadata
- **US3 depends on US1**: Recurring tasks require task completion events
- **US4 depends on US1**: Reminders require task creation with remind_at field
- **US5 depends on US1**: Search requires enhanced task metadata

## Parallel Execution Examples

- **Within US1**: Task model creation [P], Task API endpoints [P], Task form UI [P]
- **Across stories**: Kafka infrastructure setup [P], Dapr configuration [P], database migrations [P]

---

## Phase 1: Setup

### Goal
Prepare the development environment and initialize project structure with necessary dependencies for event-driven architecture.

### Tasks

- [X] T001 Create backend/src/models directory structure
- [X] T002 Create backend/src/services directory structure
- [X] T003 Create backend/src/api directory structure
- [X] T004 Create backend/src/events directory structure
- [X] T005 Create frontend/src/components directory structure
- [X] T006 Create infrastructure/dapr/components directory structure
- [X] T007 Create infrastructure/kafka/topics directory structure
- [X] T008 Install Dapr SDK for Python in backend requirements
- [X] T009 Install Kafka Python client in backend requirements
- [X] T010 Set up Dapr configuration files for pub/sub and state store

---

## Phase 2: Foundational Components

### Goal
Implement core infrastructure components that are prerequisites for all user stories: database schema updates, event schemas, and basic Dapr/Kafka integration.

### Tasks

- [X] T011 Update Task model with priority, tags, due_at, remind_at fields in backend/src/models/task.py
- [X] T012 Create RecurringTaskPattern model in backend/src/models/recurring_task.py
- [X] T013 Create Reminder model in backend/src/models/reminder.py
- [X] T014 Create Tag model in backend/src/models/tag.py
- [X] T015 Create TaskEvent model in backend/src/models/task_event.py
- [X] T016 Update database migration to add new fields to tasks table
- [X] T017 Implement TaskEvent publisher utility in backend/src/services/event_publisher.py
- [X] T018 Define Task Event Schema for Kafka in backend/src/events/schemas/task_event.py
- [X] T019 Define Reminder Event Schema for Kafka in backend/src/events/schemas/reminder_event.py
- [X] T020 Configure Dapr Kafka pub/sub component in infrastructure/dapr/components/pubsub.yaml
- [X] T021 Configure Dapr State Store component in infrastructure/dapr/components/statestore.yaml
- [X] T022 Create Kafka topic configurations for task-events, reminders, and task-updates

---

## Phase 3: User Story 1 - Enhanced Task Creation with Metadata (Priority: P1)

### Goal
Enable users to create tasks with additional metadata (priority, tags, due date, reminder time) to better organize and manage their tasks.

### Independent Test Criteria
Creating tasks with all metadata fields and verifying they are stored and displayed correctly, delivering immediate value in task organization.

### Acceptance Tests
- Given I am on the task creation screen, When I create a task with priority (High/Medium/Low), tags, due date, and reminder time, Then the task should be saved with all metadata and appear in my task list.
- Given I have created a task with metadata, When I view the task details, Then all metadata fields (priority, tags, due date, reminder time) should be displayed correctly.

### Tasks

- [X] T023 [P] [US1] Implement TaskService.create_task_with_metadata in backend/src/services/task_service.py
- [X] T024 [P] [US1] Implement TaskService.update_task_with_metadata in backend/src/services/task_service.py
- [X] T025 [P] [US1] Create Task API endpoints for enhanced task creation in backend/src/api/v1/tasks.py
- [X] T026 [P] [US1] Create Task API endpoints for enhanced task retrieval in backend/src/api/v1/tasks.py
- [X] T027 [P] [US1] Implement Task API validation for new metadata fields in backend/src/api/v1/tasks.py
- [X] T028 [P] [US1] Create TaskForm component with metadata inputs in frontend/src/components/TaskForm.jsx
- [X] T029 [P] [US1] Implement priority selection dropdown in TaskForm.jsx
- [X] T030 [P] [US1] Implement tag input field in TaskForm.jsx
- [X] T031 [P] [US1] Implement due date picker in TaskForm.jsx
- [X] T032 [P] [US1] Implement reminder time picker in TaskForm.jsx
- [X] T033 [US1] Update TaskList component to display metadata in frontend/src/components/TaskList.jsx
- [X] T034 [US1] Implement TaskDetail component to show all metadata in frontend/src/components/TaskDetail.jsx
- [X] T035 [US1] Create unit tests for enhanced task creation in backend/tests/unit/test_task_service.py
- [X] T036 [US1] Create integration tests for enhanced task API endpoints in backend/tests/integration/test_task_api.py

---

## Phase 4: User Story 2 - Task Filtering and Sorting (Priority: P1)

### Goal
Allow users to filter and sort tasks by status, priority, tags, and due date to quickly find and focus on important tasks.

### Independent Test Criteria
Applying various filters and sorting options to a list of tasks and verifying the results match the criteria, delivering significant productivity benefits.

### Acceptance Tests
- Given I have tasks with different statuses, priorities, tags, and due dates, When I apply a filter for high priority tasks, Then only high priority tasks should be displayed in the list.
- Given I have multiple tasks, When I sort by due date, Then tasks should be ordered chronologically by their due date.
- Given I have tasks with various tags, When I filter by a specific tag, Then only tasks with that tag should be displayed.

### Tasks

- [X] T037 [P] [US2] Implement TaskService.filter_tasks_by_priority in backend/src/services/task_service.py
- [X] T038 [P] [US2] Implement TaskService.filter_tasks_by_status in backend/src/services/task_service.py
- [X] T039 [P] [US2] Implement TaskService.filter_tasks_by_tags in backend/src/services/task_service.py
- [X] T040 [P] [US2] Implement TaskService.filter_tasks_by_due_date_range in backend/src/services/task_service.py
- [X] T041 [P] [US2] Implement TaskService.sort_tasks_by_due_date in backend/src/services/task_service.py
- [X] T042 [P] [US2] Implement TaskService.sort_tasks_by_priority in backend/src/services/task_service.py
- [X] T043 [P] [US2] Implement TaskService.sort_tasks_alphabetically in backend/src/services/task_service.py
- [X] T044 [P] [US2] Implement multi-criteria sorting in backend/src/services/task_service.py
- [X] T045 [P] [US2] Create Task API endpoints for filtering in backend/src/api/v1/tasks.py
- [X] T046 [P] [US2] Create Task API endpoints for sorting in backend/src/api/v1/tasks.py
- [X] T047 [US2] Update TaskList component with filtering controls in frontend/src/components/TaskList.jsx
- [X] T048 [US2] Update TaskList component with sorting controls in frontend/src/components/TaskList.jsx
- [X] T049 [US2] Implement filter UI controls in frontend/src/components/TaskFilters.jsx
- [X] T050 [US2] Implement sort UI controls in frontend/src/components/TaskSortControls.jsx
- [X] T051 [US2] Create unit tests for filtering and sorting logic in backend/tests/unit/test_task_service.py
- [X] T052 [US2] Create integration tests for filtering and sorting API endpoints in backend/tests/integration/test_task_api.py

---

## Phase 5: User Story 3 - Automated Recurring Tasks (Priority: P1)

### Goal
Automatically generate new task instances when recurring tasks are completed, eliminating the need to manually recreate routine tasks.

### Independent Test Criteria
Completing a recurring task and verifying that a new instance is automatically created according to the recurrence pattern, delivering core automation value.

### Acceptance Tests
- Given I have a recurring task in my list, When I mark the task as completed, Then a new instance of the same task should be automatically created based on its recurrence pattern (daily, weekly, monthly).
- Given I have a recurring task with a specific pattern, When the recurrence pattern changes, Then future instances should follow the new pattern.

### Tasks

- [X] T053 [P] [US3] Implement RecurringTaskService in backend/src/services/recurring_service.py
- [X] T054 [P] [US3] Create RecurringTaskPattern API endpoints in backend/src/api/v1/recurring.py
- [X] T055 [P] [US3] Implement RecurringTaskService.create_pattern in backend/src/services/recurring_service.py
- [X] T056 [P] [US3] Implement RecurringTaskService.update_pattern in backend/src/services/recurring_service.py
- [X] T057 [P] [US3] Implement RecurringTaskService.calculate_next_occurrence in backend/src/services/recurring_service.py
- [X] T058 [P] [US3] Create TaskCompletedEventHandler in backend/src/events/handlers/task_completed_handler.py
- [X] T059 [P] [US3] Implement logic to detect recurring tasks in task_completed_handler.py
- [X] T060 [P] [US3] Implement logic to create next recurring task instance in task_completed_handler.py
- [X] T061 [P] [US3] Publish task creation event to Kafka in task_completed_handler.py
- [X] T062 [P] [US3] Create RecurringTaskForm component in frontend/src/components/RecurringTaskForm.jsx
- [X] T063 [US3] Update TaskForm to include recurring task options in frontend/src/components/TaskForm.jsx
- [X] T064 [US3] Implement recurring task indicators in TaskList.jsx
- [X] T065 [US3] Create unit tests for recurring task logic in backend/tests/unit/test_recurring_service.py
- [X] T066 [US3] Create integration tests for recurring task API endpoints in backend/tests/integration/test_recurring_api.py
- [X] T067 [US3] Create integration tests for recurring task event handler in backend/tests/integration/test_task_completed_handler.py

---

## Phase 6: User Story 4 - Time-Based Reminders (Priority: P1)

### Goal
Send time-based reminders to users at specified times to ensure they don't miss important deadlines.

### Independent Test Criteria
Setting a reminder for a task and verifying that the notification is delivered at the specified time, delivering the core value of timely alerts.

### Acceptance Tests
- Given I am viewing a task, When I set a reminder time for that task, Then the system should schedule a notification to be sent at the specified time.
- Given I have set a reminder for a task, When the reminder time arrives, Then I should receive a notification about the task.

### Tasks

- [X] T068 [P] [US4] Implement ReminderService in backend/src/services/reminder_service.py
- [X] T069 [P] [US4] Create Reminder API endpoints in backend/src/api/v1/reminders.py
- [X] T070 [P] [US4] Implement ReminderService.schedule_reminder in backend/src/services/reminder_service.py
- [X] T071 [P] [US4] Implement ReminderService.cancel_reminder in backend/src/services/reminder_service.py
- [X] T072 [P] [US4] Implement ReminderService.get_upcoming_reminders in backend/src/services/reminder_service.py
- [X] T073 [P] [US4] Create ReminderEventHandler in backend/src/events/handlers/reminder_handler.py
- [X] T074 [P] [US4] Integrate with Dapr Jobs API for time-accurate scheduling in reminder_service.py
- [X] T075 [P] [US4] Publish reminder events to Kafka in reminder_handler.py
- [X] T076 [P] [US4] Create ReminderPanel component in frontend/src/components/ReminderPanel.jsx
- [X] T077 [P] [US4] Update TaskForm to include reminder time selection in frontend/src/components/TaskForm.jsx
- [X] T078 [US4] Update TaskDetail to show reminder information in frontend/src/components/TaskDetail.jsx
- [X] T079 [US4] Implement reminder notification UI in frontend/src/components/ReminderNotification.jsx
- [X] T080 [US4] Create unit tests for reminder service in backend/tests/unit/test_reminder_service.py
- [X] T081 [US4] Create integration tests for reminder API endpoints in backend/tests/integration/test_reminder_api.py
- [X] T082 [US4] Create integration tests for reminder event handler in backend/tests/integration/test_reminder_handler.py

---

## Phase 7: User Story 5 - Task Search Capabilities (Priority: P2)

### Goal
Enable users to search through tasks by content, tags, or metadata to quickly find specific tasks among a large collection.

### Independent Test Criteria
Searching for tasks using different criteria and verifying that relevant results are returned.

### Acceptance Tests
- Given I have multiple tasks with different content and tags, When I enter search terms, Then the system should return tasks that match the search criteria.

### Tasks

- [X] T083 [P] [US5] Implement TaskService.search_tasks in backend/src/services/task_service.py
- [X] T084 [P] [US5] Implement full-text search functionality in backend/src/services/task_service.py
- [X] T085 [P] [US5] Create Task API endpoint for search in backend/src/api/v1/tasks.py
- [X] T086 [P] [US5] Optimize database indexes for search performance in database migrations
- [X] T087 [P] [US5] Create SearchBar component in frontend/src/components/SearchBar.jsx
- [X] T088 [P] [US5] Integrate search functionality with TaskList component in frontend/src/components/TaskList.jsx
- [X] T089 [US5] Implement search result highlighting in frontend/src/components/TaskList.jsx
- [X] T090 [US5] Create search results page component in frontend/src/pages/SearchResultsPage.jsx
- [X] T091 [US5] Create unit tests for search functionality in backend/tests/unit/test_task_service.py
- [X] T092 [US5] Create integration tests for search API endpoint in backend/tests/integration/test_task_api.py

---

## Phase 8: Polish & Cross-Cutting Concerns

### Goal
Address cross-cutting concerns, finalize documentation, and ensure system reliability and observability.

### Tasks

- [X] T093 Implement error handling and logging for all services in backend/src/utils/logger.py
- [X] T094 Add comprehensive validation for all API endpoints in backend/src/api/v1/deps.py
- [X] T095 Implement graceful error handling for Kafka connection issues in event handlers
- [X] T096 Add retry logic for failed event processing in event handlers
- [X] T097 Implement health checks for all services in backend/src/api/v1/health.py
- [X] T098 Add monitoring and metrics collection for key operations
- [X] T099 Update documentation with new API endpoints and usage examples
- [X] T100 Perform end-to-end testing of all user stories
- [X] T101 Conduct performance testing for filtering, sorting, and search operations
- [X] T102 Review and optimize database queries for efficiency
- [X] T103 Finalize Dapr configuration for production deployment
- [X] T104 Prepare deployment manifests for Kubernetes