# Check Microservice

A simple Python microservice built with Flask that appends `--CHECKED` to any text string sent to it via a POST request.

## Description

This microservice provides a single POST endpoint (`/check`) that accepts JSON data containing a text string, appends `--CHECKED` to it, and returns the modified string as a JSON response.

## Features

- Simple POST endpoint for text processing
- JSON request/response format
- Comprehensive error handling
- Health check endpoint
- Logging support

## Requirements

- Python 3.7 or higher
- pip (Python package manager)

## Installation

1. Clone or download this repository to your local machine

2. Navigate to the project directory:
   ```bash
   cd /Users/srini/projects/check_with_api
   ```

3. (Optional but recommended) Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Service

Start the Flask development server:

```bash
python app.py
```

The service will start on `http://localhost:5000`

You should see output similar to:
```
INFO:__main__:Starting Flask microservice on port 5000...
 * Running on http://0.0.0.0:5000
```

## API Endpoints

### POST /check

Appends `--CHECKED` to the provided text string.

**Request Format:**
```json
{
  "text": "your string here"
}
```

**Response Format (Success):**
```json
{
  "result": "your string here--CHECKED"
}
```

**Response Format (Error):**
```json
{
  "error": "error message"
}
```

**Status Codes:**
- `200 OK` - Success
- `400 Bad Request` - Invalid input (missing JSON, missing 'text' field, or non-string value)
- `500 Internal Server Error` - Unexpected server error

### GET /health

Health check endpoint to verify the service is running.

**Response:**
```json
{
  "status": "healthy",
  "service": "check-microservice"
}
```

## Usage Examples

### Using curl

**Basic request:**
```bash
curl -X POST http://localhost:5000/check \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello World"}'
```

**Expected response:**
```json
{
  "result": "Hello World--CHECKED"
}
```

**Health check:**
```bash
curl http://localhost:5000/health
```

### Using Python requests

```python
import requests

url = "http://localhost:5000/check"
data = {"text": "Hello World"}

response = requests.post(url, json=data)
print(response.json())
# Output: {'result': 'Hello World--CHECKED'}
```

### Using JavaScript fetch

```javascript
fetch('http://localhost:5000/check', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({ text: 'Hello World' })
})
  .then(response => response.json())
  .then(data => console.log(data));
// Output: {result: 'Hello World--CHECKED'}
```

## Error Handling

The service handles the following error cases:

1. **Missing JSON data:**
   ```bash
   curl -X POST http://localhost:5000/check
   ```
   Response: `{"error": "Invalid request: JSON data required"}`

2. **Missing 'text' field:**
   ```bash
   curl -X POST http://localhost:5000/check \
     -H "Content-Type: application/json" \
     -d '{"message": "Hello"}'
   ```
   Response: `{"error": "Invalid request: 'text' field is required"}`

3. **Non-string 'text' value:**
   ```bash
   curl -X POST http://localhost:5000/check \
     -H "Content-Type: application/json" \
     -d '{"text": 123}'
   ```
   Response: `{"error": "Invalid request: 'text' must be a string"}`

## Development

The service runs in debug mode by default when started with `python app.py`. This enables:
- Auto-reload on code changes
- Detailed error messages
- Interactive debugger

For production deployment, consider using a production WSGI server like Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Docker Deployment

### Building the Docker Image

Build the Docker image locally:

```bash
docker build -t check-microservice:latest .
```

Build with a specific version tag:

```bash
docker build -t check-microservice:1.0.0 .
```

### Running the Container Locally

Run the container with port mapping:

```bash
docker run -d -p 5000:5000 --name check-service check-microservice:latest
```

Run with logs visible:

```bash
docker run -p 5000:5000 --name check-service check-microservice:latest
```

Test the running container:

```bash
# Health check
curl http://localhost:5000/health

# Test the /check endpoint
curl -X POST http://localhost:5000/check \
  -H "Content-Type: application/json" \
  -d '{"text": "Docker test"}'
```

Stop and remove the container:

```bash
docker stop check-service
docker rm check-service
```

### Pushing to a Container Registry

Tag the image for your registry (replace with your registry URL):

```bash
# Docker Hub
docker tag check-microservice:latest yourusername/check-microservice:latest
docker tag check-microservice:latest yourusername/check-microservice:1.0.0

# Private registry
docker tag check-microservice:latest registry.example.com/check-microservice:latest
docker tag check-microservice:latest registry.example.com/check-microservice:1.0.0
```

Push to the registry:

```bash
# Docker Hub
docker push yourusername/check-microservice:latest
docker push yourusername/check-microservice:1.0.0

# Private registry
docker push registry.example.com/check-microservice:latest
docker push registry.example.com/check-microservice:1.0.0
```

## Kubernetes Deployment with Helm

### Prerequisites

- **Helm 3.x** installed ([Installation Guide](https://helm.sh/docs/intro/install/))
- **kubectl** configured to access your Kubernetes cluster
- A running **Kubernetes cluster** (local or cloud-based)

Verify prerequisites:

```bash
helm version
kubectl version --client
kubectl cluster-info
```

### Installing the Helm Chart

Install the chart with default values:

```bash
helm install check-service ./helm/check-microservice
```

Install with a custom release name:

```bash
helm install my-check-service ./helm/check-microservice
```

Install in a specific namespace:

```bash
kubectl create namespace microservices
helm install check-service ./helm/check-microservice --namespace microservices
```

### Customizing the Deployment

Override values using the `--set` flag:

```bash
helm install check-service ./helm/check-microservice \
  --set replicaCount=3 \
  --set image.tag=1.0.0 \
  --set resources.limits.memory=1Gi
```

Create a custom values file (`my-values.yaml`):

```yaml
replicaCount: 3

image:
  repository: yourusername/check-microservice
  tag: "1.0.0"

resources:
  limits:
    cpu: 1000m
    memory: 1Gi
  requests:
    cpu: 500m
    memory: 512Mi

autoscaling:
  enabled: true
  minReplicas: 2
  maxReplicas: 10
  targetCPUUtilizationPercentage: 75
```

Install with custom values:

```bash
helm install check-service ./helm/check-microservice -f my-values.yaml
```

### Enabling Autoscaling

Enable Horizontal Pod Autoscaler (HPA):

```bash
helm install check-service ./helm/check-microservice \
  --set autoscaling.enabled=true \
  --set autoscaling.minReplicas=2 \
  --set autoscaling.maxReplicas=10 \
  --set autoscaling.targetCPUUtilizationPercentage=80
```

Or update an existing deployment:

```bash
helm upgrade check-service ./helm/check-microservice \
  --set autoscaling.enabled=true
```

### Upgrading the Deployment

Upgrade with new values:

```bash
helm upgrade check-service ./helm/check-microservice \
  --set image.tag=1.1.0
```

Upgrade with a custom values file:

```bash
helm upgrade check-service ./helm/check-microservice -f my-values.yaml
```

View upgrade history:

```bash
helm history check-service
```

Rollback to a previous revision:

```bash
helm rollback check-service 1
```

### Uninstalling the Chart

Remove the deployment:

```bash
helm uninstall check-service
```

Remove from a specific namespace:

```bash
helm uninstall check-service --namespace microservices
```

### Accessing the Service

The service is deployed as ClusterIP by default. Use port-forwarding for local access:

```bash
kubectl port-forward service/check-service-check-microservice 8080:80
```

Then access the service at `http://localhost:8080`:

```bash
# Health check
curl http://localhost:8080/health

# Test endpoint
curl -X POST http://localhost:8080/check \
  -H "Content-Type: application/json" \
  -d '{"text": "Kubernetes test"}'
```

To expose the service externally, change the service type to LoadBalancer:

```bash
helm upgrade check-service ./helm/check-microservice \
  --set service.type=LoadBalancer
```

## Configuration

### Key Configuration Options

The Helm chart supports the following configuration options in `values.yaml`:

#### Replica Configuration
```yaml
replicaCount: 2  # Number of pod replicas
```

#### Image Configuration
```yaml
image:
  repository: check-microservice  # Container image repository
  pullPolicy: IfNotPresent        # Image pull policy
  tag: "latest"                   # Image tag
```

#### Service Configuration
```yaml
service:
  type: ClusterIP    # Service type (ClusterIP, NodePort, LoadBalancer)
  port: 80           # Service port
  targetPort: 5000   # Container port
```

#### Resource Limits
```yaml
resources:
  limits:
    cpu: 500m        # Maximum CPU
    memory: 512Mi    # Maximum memory
  requests:
    cpu: 250m        # Requested CPU
    memory: 256Mi    # Requested memory
```

#### Autoscaling Configuration
```yaml
autoscaling:
  enabled: false                        # Enable/disable HPA
  minReplicas: 2                        # Minimum replicas
  maxReplicas: 10                       # Maximum replicas
  targetCPUUtilizationPercentage: 80    # Target CPU %
```

#### Health Check Configuration
```yaml
livenessProbe:
  httpGet:
    path: /health
    port: 5000
  initialDelaySeconds: 30
  periodSeconds: 10
  timeoutSeconds: 5
  failureThreshold: 3

readinessProbe:
  httpGet:
    path: /health
    port: 5000
  initialDelaySeconds: 10
  periodSeconds: 5
  timeoutSeconds: 3
  failureThreshold: 3
```

### Overriding Default Values

You can override any value using the `--set` flag:

```bash
helm install check-service ./helm/check-microservice \
  --set replicaCount=5 \
  --set image.tag=1.0.0 \
  --set service.type=LoadBalancer \
  --set resources.limits.cpu=1000m \
  --set resources.limits.memory=1Gi
```

Or create a custom values file and use it:

```bash
helm install check-service ./helm/check-microservice -f custom-values.yaml
```

## Testing the Deployment

### Verify Deployment Status

Check if pods are running:

```bash
kubectl get pods -l app.kubernetes.io/name=check-microservice
```

Check deployment status:

```bash
kubectl get deployment
```

View pod logs:

```bash
kubectl logs -l app.kubernetes.io/name=check-microservice
```

Describe the deployment:

```bash
kubectl describe deployment check-service-check-microservice
```

### Testing the /health Endpoint

Using port-forward:

```bash
# Start port-forward in one terminal
kubectl port-forward service/check-service-check-microservice 8080:80

# In another terminal, test the health endpoint
curl http://localhost:8080/health
```

Expected response:

```json
{
  "status": "healthy",
  "service": "check-microservice"
}
```

### Testing the /check Endpoint

Test with a simple request:

```bash
curl -X POST http://localhost:8080/check \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello Kubernetes"}'
```

Expected response:

```json
{
  "result": "Hello Kubernetes--CHECKED"
}
```

Test with various inputs:

```bash
# Test with a longer string
curl -X POST http://localhost:8080/check \
  -H "Content-Type: application/json" \
  -d '{"text": "This is a production deployment"}'

# Test error handling (missing text field)
curl -X POST http://localhost:8080/check \
  -H "Content-Type: application/json" \
  -d '{}'

# Test error handling (invalid JSON)
curl -X POST http://localhost:8080/check \
  -H "Content-Type: application/json" \
  -d 'invalid'
```

### Port-Forwarding for Local Testing

Forward to a specific pod:

```bash
# Get pod name
kubectl get pods -l app.kubernetes.io/name=check-microservice

# Forward to specific pod
kubectl port-forward pod/check-service-check-microservice-xxxxx-xxxxx 8080:5000
```

Forward to the service (load-balanced across all pods):

```bash
kubectl port-forward service/check-service-check-microservice 8080:80
```

### Monitoring and Debugging

Watch pod status in real-time:

```bash
kubectl get pods -l app.kubernetes.io/name=check-microservice -w
```

Stream logs from all pods:

```bash
kubectl logs -f -l app.kubernetes.io/name=check-microservice
```

Execute commands inside a pod:

```bash
kubectl exec -it deployment/check-service-check-microservice -- /bin/sh
```

Check HPA status (if autoscaling is enabled):

```bash
kubectl get hpa
kubectl describe hpa check-service-check-microservice
```

## License

This project is provided as-is for educational and development purposes.