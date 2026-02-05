# Kubernetes Deployment for Todo App

This guide explains how to deploy your frontend and backend applications to Kubernetes.

## Prerequisites

1. Docker images for your frontend and backend applications built and available
2. A running Kubernetes cluster (Minikube, Kind, Docker Desktop Kubernetes, etc.)
3. kubectl configured to connect to your cluster

## Steps to Deploy

### 1. Update Image Names

First, update the deployment files with your actual Docker image names:

- In `backend-deployment.yaml`, replace `your-backend-image:latest` with your actual backend image
- In `frontend-deployment.yaml`, replace `your-frontend-image:latest` with your actual frontend image

### 2. Update Secrets

Encode your sensitive data as base64 and update `secrets.yaml`:

```bash
# Example for encoding values
echo -n 'your-database-url' | base64
echo -n 'your-auth-secret' | base64
```

Then replace the placeholder values in `secrets.yaml` with your encoded values.

### 3. Deploy to Kubernetes

Run the deployment script:

```bash
chmod +x deploy.sh
./deploy.sh
```

Or deploy manually:

```bash
# Create namespace
kubectl apply -f namespace.yaml

# Apply config
kubectl apply -f configmaps.yaml -n todo-app
kubectl apply -f secrets.yaml -n todo-app

# Deploy applications
kubectl apply -f backend-deployment.yaml -n todo-app
kubectl apply -f frontend-deployment.yaml -n todo-app
```

### 4. Check Deployment Status

```bash
kubectl get pods -n todo-app
kubectl get services -n todo-app
```

### 5. Access Your Applications

- Frontend: Get the external IP with `kubectl get service frontend-service -n todo-app`
- Backend: Accessible internally at `http://backend-service:7860` from within the cluster

## Local Kubernetes Setup Options

If you don't have a Kubernetes cluster, you can set one up locally:

### Option 1: Docker Desktop
- Enable Kubernetes in Docker Desktop settings

### Option 2: Minikube
```bash
minikube start
```

### Option 3: Kind (Kubernetes in Docker)
```bash
kind create cluster
```

## Troubleshooting

- Check pod status: `kubectl get pods -n todo-app`
- View pod logs: `kubectl logs <pod-name> -n todo-app`
- Describe pod for details: `kubectl describe pod <pod-name> -n todo-app`
- Check service endpoints: `kubectl get endpoints -n todo-app`