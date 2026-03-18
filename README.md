# Streamlit App — Kubernetes CI/CD Pipeline

A production-style CI/CD pipeline that automatically builds, pushes, and deploys a Streamlit web application to a Kubernetes cluster on GCP using Jenkins.

This project demonstrates a real-world DevOps workflow where a developer simply pushes code to GitHub and the entire build, containerization, and deployment process happens automatically — no manual steps required. It is useful for:

- **Learning DevOps end-to-end** — covers Git, Docker, Jenkins, and Kubernetes in one project
- **Automating deployments** — eliminates manual deployments; every code change is deployed automatically within minutes
- **Zero-downtime updates** — Kubernetes rolling updates ensure the app stays available during deployments
- **Scalability** — Kubernetes runs 2 replicas by default and can scale up easily
- **Portability** — the app runs in Docker containers, making it environment-independent
- **Real CI/CD practice** — mirrors how production teams ship software in the industry

Whether you are learning DevOps, building a portfolio project, or setting up a foundation for a larger application, this project provides a fully working pipeline from code to production.

---

## Architecture Overview

```mermaid
flowchart LR
    DEV["💻 Developer\nLocal Laptop"]
    GH["🐙 GitHub\nsaneja1/testjenkins"]
    JK["⚙️ Jenkins\nk8s-ai-app VM\n:8080"]
    IMG["🖼️ Local Docker Image\nsaneja1/streamlit-app\n:BUILD_NUM"]
    DH["🐳 Docker Hub\nsaneja1/streamlit-app\n:BUILD_NUM"]
    KM["🖥️ k8s-master-01\n10.138.0.2:6443"]
    KW["🖥️ k8s-worker-01\n136.109.252.28"]
    POD1["📦 Pod 1\nstreamlit-app"]
    POD2["📦 Pod 2\nstreamlit-app"]
    USER["🌐 End User\n:30080"]

    DEV -->|"git push"| GH
    GH -->|"pollSCM every 3 mins"| JK
    JK -->|"1. Checkout"| GH
    JK -->|"2. docker build"| IMG
    IMG -->|"3. docker push"| DH
    JK -->|"4. kubectl apply"| KM
    KM -->|"schedule pods"| KW
    DH -->|"pull image\non pod creation"| KW
    KW --> POD1
    KW --> POD2
    USER -->|"NodePort :30080"| KW
```

---

## Tech Stack

| Component | Technology |
|---|---|
| Application | Python / Streamlit |
| Containerization | Docker |
| Container Registry | Docker Hub |
| CI/CD | Jenkins (systemd on GCP VM) |
| Orchestration | Kubernetes (self-managed on GCP) |
| Source Control | GitHub |

---

## Project Structure

```
testjenkins/
├── app.py                  # Streamlit web application
├── Dockerfile              # Container image definition
├── Jenkinsfile             # CI/CD pipeline definition (5 stages)
├── k8s-deployment.yaml     # Kubernetes Deployment + NodePort Service
├── requirements.txt        # Python dependencies
└── README.md
```

---

## Pipeline Stages

The `Jenkinsfile` defines 5 automated stages:

1. **Checkout** — Clones the latest code from GitHub
2. **Build Docker Image** — Builds image tagged as `saneja1/streamlit-app:BUILD_NUMBER`
3. **Push to Docker Hub** — Pushes image to Docker Hub registry
4. **Deploy to Kubernetes** — Runs `kubectl apply` to update the deployment
5. **Verify** — Confirms the rollout completed successfully

---

## Prerequisites

### Infrastructure
- GCP VM for Jenkins (`k8s-ai-app`) with:
  - Java 17+
  - Docker installed
  - `kubectl` installed
  - Jenkins running as `jenkins` user (via systemd)
- GCP Kubernetes cluster:
  - `k8s-master-01` — control plane
  - `k8s-worker-01` — workload node
- Firewall rules open for ports `8080` (Jenkins) and `30080` (app)

### Jenkins Credentials
Configure these in Jenkins → Manage Jenkins → Credentials:

| ID | Type | Description |
|---|---|---|
| `github-credentials` | Username/Password | GitHub personal access token |
| `dockerhub-credentials` | Username/Password | Docker Hub personal access token |

### kubeconfig
The `jenkins` user needs kubeconfig to access the cluster:
```bash
sudo mkdir -p /var/lib/jenkins/.kube
sudo cp /home/<user>/.kube/config /var/lib/jenkins/.kube/config
sudo chown -R jenkins:jenkins /var/lib/jenkins/.kube
```

---

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/saneja1/testjenkins.git
cd testjenkins
```

### 2. Run locally (for development/testing)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
Access at `http://localhost:8501`

### 3. Deploy via Jenkins Pipeline
The main deployment path for this project is through Jenkins and Kubernetes — not Docker directly. Jenkins handles the full build and deploy cycle:

1. Open Jenkins at `http://<jenkins-ip>:8080`
2. Create a new **Pipeline** job
3. Set **Pipeline script from SCM** → Git → `https://github.com/saneja1/testjenkins`
4. Click **Build Now** or wait for auto-trigger (every 3 minutes)

Jenkins will automatically:
- Build the Docker image and push it to Docker Hub
- Deploy pods to the Kubernetes cluster via `kubectl apply`

### 4. Access the deployed app
```
http://<worker-node-ip>:30080
```

---

## Making Changes

Any code change pushed to the `master` branch will automatically trigger a new deployment:

```bash
# Example: change background color
git add app.py
git commit -m "Change background color"
git push
```

Jenkins detects the change within 3 minutes via `pollSCM`, builds a new Docker image with an incremented tag, and deploys it to the cluster.

---

## Kubernetes Resources

| Resource | Details |
|---|---|
| Deployment | `streamlit-app`, 2 replicas |
| Service | NodePort, port `30080` → container `8501` |
| Image | `saneja1/streamlit-app:BUILD_NUMBER` |

Check running pods:
```bash
kubectl get pods -o wide
kubectl describe pod <pod-name> | grep Image
```

---

## Jenkins Setup (systemd)

Jenkins is installed via apt and runs as a systemd service:

```bash
# Start
sudo systemctl start jenkins

# Stop
sudo systemctl stop jenkins

# Restart
sudo systemctl restart jenkins

# Check status
sudo systemctl status jenkins

# View logs
sudo journalctl -u jenkins -f
```

Jenkins home directory: `/opt/jenkins-home`
