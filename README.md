# Event-Driven Task Management System

This project implements an event-driven task management system with advanced features including recurring tasks, time-based reminders, and enhanced task metadata.

## Features

- **Enhanced Task Creation**: Tasks now support priority levels (High/Medium/Low), tags, due dates, and reminder times
- **Task Filtering and Sorting**: Filter tasks by status, priority, tags, and due date range; sort by due date, priority, or alphabetically
- **Recurring Tasks**: Automatically generate new task instances when recurring tasks are completed
- **Time-Based Reminders**: Send notifications at specified times using Dapr Jobs API
- **Task Search**: Search through tasks by content, tags, or metadata

## Architecture

The system follows an event-driven architecture using:
- **Dapr**: For service-to-service invocation, state management, and pub/sub messaging
- **Kafka**: As the message broker for task events and reminders
- **PostgreSQL**: For persistent storage of task data
- **FastAPI**: For building the API endpoints

## Components

### Backend Services
- `TaskService`: Handles task creation, updates, filtering, and sorting
- `RecurringTaskService`: Manages recurring task patterns and next occurrence calculation
- `ReminderService`: Handles scheduling and management of reminders
- `EventPublisher`: Publishes events to Kafka via Dapr pub/sub

### Event Handlers
- `TaskCompletedEventHandler`: Processes task completion events and creates recurring task instances
- `ReminderEventHandler`: Handles reminder events and triggers notifications

### API Endpoints
- `/api/{user_id}/tasks`: Enhanced task management with metadata support
- `/api/{user_id}/recurring`: Recurring task pattern management
- `/api/{user_id}/reminders`: Reminder scheduling and management
- `/api/{user_id}/tasks/search`: Task search functionality

### Frontend Components
- `TaskForm`: Enhanced form with metadata inputs
- `TaskList`: Displays tasks with metadata and filtering/sorting controls
- `TaskDetail`: Shows all task metadata
- `TaskFilters`: UI controls for filtering tasks
- `TaskSortControls`: UI controls for sorting tasks
- `RecurringTaskForm`: Form for configuring recurring tasks
- `ReminderPanel`: Panel for managing reminders
- `ReminderNotification`: UI for displaying reminder notifications
- `SearchBar`: Component for searching tasks

## Event Flow

1. When a user creates a task with metadata, the `TaskService` stores the task and publishes a "created" event to Kafka via Dapr
2. When a user marks a task as completed, a "completed" event is published
3. The `TaskCompletedEventHandler` processes the completion event and, if the task is recurring, creates a new instance based on the recurrence pattern
4. When a user schedules a reminder, the `ReminderService` stores the reminder and integrates with Dapr Jobs API for time-accurate scheduling
5. At the reminder time, the `ReminderEventHandler` processes the event and marks the reminder as sent

## Setup

### Prerequisites
- Docker and Docker Compose
- Kubernetes cluster (Minikube for local development)
- Dapr CLI installed
- Python 3.11+

### Local Development
1. Install Dapr: `dapr init`
2. Start Kafka: `docker-compose up -d`
3. Install backend dependencies: `pip install -r requirements.txt`
4. Run the backend with Dapr: `dapr run --app-id todo-backend --app-port 8000 -- python main.py`
5. Set up the frontend: `npm install && npm start`

## Deployment

The application can be deployed to Kubernetes with the provided manifests in the `k8s/` directory. The deployment includes Dapr sidecars for each service to handle pub/sub, state management, and service invocation.

## Testing

Unit tests for the service layer and integration tests for the API endpoints can be found in the `backend/tests/` directory. Run them with `pytest`.

## Monitoring and Observability

Health checks are available at `/health`, `/health/live`, and `/health/ready` endpoints. The system includes error handling and logging for all services.