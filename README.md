# CI&CD – End-to-End DevOps Project



A python based application deployed using an end-to-end DevOps pipeline. This project demonstrates practical implementation of CI/CD, containerization, security scanning, Kubernetes orchestration and GitOps tools.

**This is an independently developed hands-on DevOps project.**

## Project Overview

The application allows users to manage tasks through a web interface. Flask handles the application logic, while Redis provides task data storage.

The primary objective is to automate the software delivery lifecycle, from source code checkout and quality analysis to container image creation and Kubernetes deployment.

## Technology Stack

| Category | Tools |
|---|---|
| Application | Python, Flask |
| Database | Redis |
| Version Control | Git, GitHub |
| CI/CD | Jenkins |
| Code Quality | SonarQube |
| Artifact Management | Nexus Repository |
| Containerization | Docker |
| Security Scanning | Trivy |
| Container Registry | Docker Hub |
| Container Orchestration | Kubernetes |
| Cloud Platform | AWS |
| Managed Kubernetes | Amazon EKS |
| GitOps | Argo CD |

## Architecture

```text
              Developer
                  |
                  v
              GitHub
                  |
                  v
               Jenkins
                  |
          +-------+--------+
          |                |
          v                v
      SonarQube         Python Build
          |                |
          v                v
      Quality Gate       Nexus
          |
          v
      Docker Build
          |
          v
       Trivy Scan
          |
          v
      Docker Hub
          |
          v
       AWS EKS
          |
     Kubernetes
       /     \
      v       v
   Flask     Redis
   App       Database

     Argo CD
        |
        v
  GitHub Repository
  (Kubernetes Manifests)
```

*The Jenkins deployment and Argo CD GitOps workflows are being integrated into a single deployment process.*

## CI/CD Pipeline

The Jenkins pipeline implements the following stages:

1. **Workspace Cleanup:** Cleans the Jenkins workspace.
2. **Source Code Checkout:** Retrieves application code from GitHub.
3. **Code Quality Analysis:** Executes SonarQube static code analysis.
4. **Quality Gate:** Validates code quality conditions and blocks the pipeline when the gate fails.
5. **Application Build:** Creates the Python application package.
6. **Artifact Upload:** Publishes build artifacts to Nexus.
7. **Docker Image Build:** Builds application and Redis container images.
8. **Security Scanning:** Uses Trivy to scan container images for vulnerabilities.
9. **Image Publishing:** Pushes versioned images to Docker Hub.
10. **Deployment:** Deploys the application to Amazon EKS.

## Kubernetes Implementation

The project uses Kubernetes resources to manage the application:

- Deployment for the Flask application.
- Service for application network access.
- StatefulSet for Redis.
- Kubernetes Secrets for application configuration.
- ServiceAccount and RBAC configuration.
- ResourceQuota for namespace resource management.
- Readiness and liveness probes for application health monitoring.

### Health Check Endpoints

| Endpoint | Purpose |
|---|---|
| `/healthz` | Application liveness check |
| `/readyz` | Application readiness check, including Redis connectivity |

## Argo CD – GitOps

Argo CD has been installed and configured to monitor the project's GitHub repository.

The intended GitOps workflow is:

1. Jenkins builds and scans the application image.
2. The updated image tag is committed to the Kubernetes deployment manifest in GitHub.
3. Argo CD detects the Git repository changes.
4. Argo CD synchronizes the desired Kubernetes configuration with Amazon EKS.

This separates continuous integration from continuous deployment.

## Run Locally

### Prerequisites

- Python 3.12
- Redis server
- Git

### Clone the repository

```bash
git clone https://github.com/abhilashk28/Python-Kuberbnetes-Project-.git

cd Python-Kuberbnetes-Project-
```

### Create a virtual environment

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start the application

Make sure Redis is running, then execute:

```bash
python app.py
```

Open:

```text
http://localhost:5000
```

### Production start command

```bash
gunicorn --bind 0.0.0.0:5000 --workers 2 app:app
```

## Configuration

| Variable | Default | Description |
|---|---|---|
| `REDIS_HOST` | `localhost` | Redis hostname |
| `REDIS_PORT_NUMBER` | `6379` | Redis port |
| `REDIS_PASSWORD` | None | Redis authentication password |
| `APP_TITLE` | Task Tracker | Application page heading |

## Key Learning Outcomes

Through this project, I gained practical experience in:

- Designing Jenkins CI/CD pipelines.
- Integrating SonarQube Quality Gates.
- Managing build artifacts using Nexus.
- Containerizing Python applications using Docker.
- Performing container vulnerability assessments using Trivy.
- Deploying containerized applications on Amazon EKS.
- Configuring Kubernetes networking, workloads and RBAC.
- Implementing GitOps concepts using Argo CD.
- Managing application configurations and deployment manifests.

## Repository

**GitHub:**  
https://github.com/abhilashk28/Python-Kuberbnetes-Project-

## Author

**Independently designed and implemented as a hands-on DevOps engineering project.**
