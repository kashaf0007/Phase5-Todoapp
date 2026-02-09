# Quickstart Guide: Event-Driven Task Management System

## Overview
This guide provides instructions for setting up and running the event-driven task management system with Dapr and Kafka integration.

## Prerequisites
- Docker and Docker Compose
- Kubernetes cluster (Minikube for local development)
- Dapr CLI installed
- Python 3.11+
- Access to a Kafka cluster (local or cloud-based)

## Local Development Setup

### 1. Clone and Navigate to the Repository
```bash
git clone [repository-url]
cd [repository-name]
```

### 2. Install Dapr
```bash
# Initialize Dapr in your local environment
dapr init
```

### 3. Start Kafka Locally (using Docker Compose)
```bash
# Navigate to the kafka directory in your project
cd infrastructure/kafka

# Start Kafka using Docker Compose
docker-compose up -d
```

### 4. Set Up Dapr Components
```bash
# Navigate to the dapr components directory
cd infrastructure/dapr/components

# The following components should be configured:
# - pubsub.yaml (for Kafka pub/sub)
# - statestore.yaml (for state management)
# - secrets.yaml (for secret management)
```

### 5. Install Backend Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 6. Run the Backend Application with Dapr
```bash
# Run the backend application with Dapr sidecar
dapr run --app-id todo-backend --app-port 8000 -- python src/main.py
```

### 7. Set Up the Frontend
```bash
cd frontend
npm install
npm start
```

## Environment Configuration

### Backend Environment Variables
Create a `.env` file in the backend directory with the following variables:

```env
DATABASE_URL=postgresql://user:password@localhost/dbname
DAPR_HOST=localhost
DAPR_HTTP_PORT=3500
KAFKA_BROKERS=localhost:9092
TASK_EVENTS_TOPIC=task-events
REMINDERS_TOPIC=reminders
TASK_UPDATES_TOPIC=task-updates
```

### Dapr Configuration
Ensure the following Dapr components are configured:

1. **Pub/Sub Component** (pubsub.yaml):
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: kafka-pubsub
spec:
  type: pubsub.kafka
  version: v1
  metadata:
  - name: brokers
    value: "localhost:9092"
  - name: consumerGroup
    value: "todo-app-consumer"
  - name: authRequired
    value: "false"
```

2. **State Store Component** (statestore.yaml):
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: todo-statestore
spec:
  type: state.redis
  version: v1
  metadata:
  - name: redisHost
    value: localhost:6379
  - name: redisPassword
    value: ""
```

## Running with Kubernetes

### 1. Start Minikube
```bash
minikube start
```

### 2. Install Dapr on Kubernetes
```bash
dapr init -k
```

### 3. Deploy Kafka to Kubernetes
```bash
kubectl apply -f infrastructure/k8s/kafka/
```

### 4. Deploy the Application
```bash
kubectl apply -f infrastructure/k8s/todo-app/
```

### 5. Verify the Deployment
```bash
kubectl get pods
kubectl get services
dapr list
```

## Testing the Event-Driven Features

### 1. Create a Task with Metadata
```bash
curl -X POST http://localhost:8000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Sample Task",
    "description": "A sample task with metadata",
    "priority": "high",
    "tags": ["work", "important"],
    "due_at": "2023-12-31T10:00:00Z",
    "remind_at": "2023-12-31T09:00:00Z",
    "user_id": "user123"
  }'
```

### 2. Subscribe to Task Events
The system will automatically publish events to the `task-events` topic when tasks are created, updated, or completed.

### 3. Test Recurring Tasks
```bash
curl -X POST http://localhost:8000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Daily Standup",
    "description": "Daily team standup meeting",
    "priority": "medium",
    "is_recurring": true,
    "recurrence_pattern": "daily",
    "user_id": "user123"
  }'
```

When this task is marked as completed, the system will automatically create a new instance for the next day.

### 4. Monitor Kafka Topics
You can monitor the Kafka topics to see the events flowing through the system:
```bash
# Using kafka-console-consumer (adjust for your Kafka installation)
kafka-console-consumer --bootstrap-server localhost:9092 --topic task-events --from-beginning
```

## API Endpoints

### Tasks
- `GET /api/v1/tasks` - Get all tasks with optional filtering
- `POST /api/v1/tasks` - Create a new task with metadata
- `GET /api/v1/tasks/{id}` - Get a specific task
- `PUT /api/v1/tasks/{id}` - Update a task
- `DELETE /api/v1/tasks/{id}` - Delete a task
- `POST /api/v1/tasks/{id}/complete` - Mark a task as completed

### Recurring Tasks
- `POST /api/v1/recurring` - Create a recurring task pattern
- `GET /api/v1/recurring/{taskId}` - Get recurring pattern for a task

### Reminders
- `GET /api/v1/reminders` - Get all reminders for a user
- `POST /api/v1/reminders/test` - Test reminder functionality

## Troubleshooting

### Common Issues

1. **Dapr Sidecar Not Starting**
   - Ensure Dapr is properly initialized: `dapr uninstall && dapr init`
   - Check if port 3500 is available

2. **Kafka Connection Issues**
   - Verify Kafka is running: `docker ps | grep kafka`
   - Check if the broker address in your configuration matches the running Kafka instance

3. **Database Connection Issues**
   - Ensure your database is running and accessible
   - Verify the DATABASE_URL in your environment variables

4. **Event Processing Delays**
   - Check the health of your Kafka cluster
   - Verify that consumers are properly connected to the topics
   - Review the logs for any processing errors

### Useful Commands

```bash
# Check Dapr sidecars
dapr list

# Get Dapr logs
dapr logs <app-id>

# Check Kafka topics
kafka-topics --list --bootstrap-server localhost:9092

# Describe a specific topic
kafka-topics --describe --topic task-events --bootstrap-server localhost:9092
```

## Next Steps

1. Explore the API documentation at `/docs` endpoint
2. Review the event schemas in the `events/schemas/` directory
3. Customize the Dapr components for your specific infrastructure
4. Set up monitoring and observability for your event-driven system