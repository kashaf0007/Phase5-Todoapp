#!/bin/bash

# Kubernetes deployment script for Todo App

echo "Creating namespace..."
kubectl apply -f namespace.yaml

echo "Applying ConfigMaps..."
kubectl apply -f configmaps.yaml -n todo-app

echo "Applying Secrets (update with your actual values first)..."
kubectl apply -f secrets.yaml -n todo-app

echo "Deploying backend..."
kubectl apply -f backend-deployment.yaml -n todo-app

echo "Deploying frontend..."
kubectl apply -f frontend-deployment.yaml -n todo-app

echo "Checking deployment status..."
kubectl get pods -n todo-app
kubectl get services -n todo-app

echo ""
echo "Deployment complete!"
echo "Frontend should be accessible via LoadBalancer external IP:"
echo "kubectl get service frontend-service -n todo-app"
echo ""
echo "Backend is accessible internally at: http://backend-service:7860"