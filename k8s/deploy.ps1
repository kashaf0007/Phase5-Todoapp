# PowerShell deployment script for Todo App

Write-Host "Setting Docker environment to Minikube..."
& minikube -p minikube docker-env | ForEach-Object { Invoke-Expression $_ }

Write-Host "Creating namespace..."
kubectl apply -f namespace.yaml

Write-Host "Applying ConfigMaps..."
kubectl apply -f configmaps.yaml -n todo-app

Write-Host "Applying Secrets (update with your actual values first)..."
kubectl apply -f secrets.yaml -n todo-app

Write-Host "Deploying backend..."
kubectl apply -f backend-deployment.yaml -n todo-app

Write-Host "Deploying frontend..."
kubectl apply -f frontend-deployment.yaml -n todo-app

Write-Host "Checking deployment status..."
kubectl get pods -n todo-app
kubectl get services -n todo-app

Write-Host ""
Write-Host "Deployment complete!"
Write-Host "Frontend should be accessible via LoadBalancer external IP:"
Write-Host "kubectl get service frontend-service -n todo-app"
Write-Host ""
Write-Host "Backend is accessible internally at: http://backend-service:7860"