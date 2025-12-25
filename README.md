# Kind Kubernetes Cluster for CKA Practice

This repository contains scripts to quickly set up and tear down a multi-node Kubernetes cluster using [kind](https://kind.sigs.k8s.io/) for Certified Kubernetes Administrator (CKA) exam practice.

## Cross-Platform Compatibility

These scripts work on **Windows, Mac, and Linux**. The Python scripts use only cross-platform libraries and the Docker/kubectl/kind commands are identical across all platforms.

## Prerequisites

### Required Software

- **Docker** - Container runtime
- **kind** - Kubernetes in Docker
- **kubectl** - Kubernetes command-line tool
- **Python 3.x** - To run the setup/cleanup scripts

### Installation Instructions by Platform

#### Windows

**Option 1: Using Chocolatey**
```powershell
# Install Chocolatey first from https://chocolatey.org/install

# Install Docker Desktop
choco install docker-desktop

# Install kind and kubectl
choco install kind kubectl

# Install Python
choco install python
```

**Option 2: Using Scoop**
```powershell
# Install Scoop first from https://scoop.sh/

scoop install docker kind kubectl python
```

**Option 3: Manual Installation**
- Docker Desktop: https://www.docker.com/products/docker-desktop
- kind: Download from https://kind.sigs.k8s.io/docs/user/quick-start/#installation
- kubectl: Download from https://kubernetes.io/docs/tasks/tools/install-kubectl-windows/
- Python: https://www.python.org/downloads/

#### macOS

**Using Homebrew (Recommended)**
```bash
# Install Homebrew first from https://brew.sh/

# Install all required tools
brew install docker kind kubectl python3

# Start Docker Desktop
open -a Docker
```

**Manual Installation**
- Docker Desktop: https://www.docker.com/products/docker-desktop
- kind: `brew install kind` or download from https://kind.sigs.k8s.io/
- kubectl: `brew install kubectl` or download from https://kubernetes.io/docs/tasks/tools/install-kubectl-macos/
- Python: Usually pre-installed, or `brew install python3`

#### Linux

**Ubuntu/Debian**
```bash
# Install Docker
sudo apt-get update
sudo apt-get install -y docker.io
sudo systemctl start docker
sudo systemctl enable docker
sudo usermod -aG docker $USER  # Add your user to docker group

# Install kind
curl -Lo ./kind https://kind.sigs.k8s.io/dl/v0.20.0/kind-linux-amd64
chmod +x ./kind
sudo mv ./kind /usr/local/bin/kind

# Install kubectl
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
chmod +x kubectl
sudo mv kubectl /usr/local/bin/

# Install Python (usually pre-installed)
sudo apt-get install -y python3 python3-pip
```

**Fedora/RHEL/CentOS**
```bash
# Install Docker
sudo dnf install -y docker
sudo systemctl start docker
sudo systemctl enable docker
sudo usermod -aG docker $USER

# Install kind
curl -Lo ./kind https://kind.sigs.k8s.io/dl/v0.20.0/kind-linux-amd64
chmod +x ./kind
sudo mv ./kind /usr/local/bin/kind

# Install kubectl
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
chmod +x kubectl
sudo mv kubectl /usr/local/bin/

# Install Python
sudo dnf install -y python3
```

**Arch Linux**
```bash
# Install Docker
sudo pacman -S docker
sudo systemctl start docker
sudo systemctl enable docker
sudo usermod -aG docker $USER

# Install kind and kubectl
sudo pacman -S kind kubectl

# Python (usually pre-installed)
sudo pacman -S python
```

### Verify Installation

After installation, verify all tools are working:

```bash
# Check Docker
docker --version
docker ps

# Check kind
kind --version

# Check kubectl
kubectl version --client

# Check Python
python3 --version
```

## Quick Start

### Running the Scripts

**On Windows:**
```bash
python kind-setup.py
python kind-cleanup.py
```

**On Mac/Linux:**
```bash
# Option 1: Make executable and run directly
chmod +x kind-setup.py kind-cleanup.py
./kind-setup.py
./kind-cleanup.py

# Option 2: Run with python3
python3 kind-setup.py
python3 kind-cleanup.py
```

### Setup Cluster

Create a new kind cluster with 1 control plane and 2 worker nodes:

```bash
python kind-setup.py
```

This will:
- Create a `kind-config.yaml` file if it doesn't exist
- Create a cluster named `cka-practice`
- Verify the nodes are ready

### Cleanup Cluster

Remove the cluster and clean up Docker resources:

```bash
python kind-cleanup.py
```

This will:
- Delete all kind clusters
- Remove dangling Docker images
- Remove dangling Docker volumes
- Optionally remove cached kind node images (saves ~1GB)

## Cluster Configuration

The cluster is configured with:
- **1 Control Plane Node**: `cka-practice-control-plane`
- **2 Worker Nodes**: `cka-practice-worker`, `cka-practice-worker2`
- **Kubernetes Version**: v1.29.0

You can modify the configuration in [kind-config.yaml](kind-config.yaml).

## Accessing Cluster Nodes (CKA Practice)

In the CKA exam, you'll often need to SSH into nodes to access configuration files. With kind, nodes run as Docker containers, so you access them differently:

### Access Control Plane Node

```bash
docker exec -it cka-practice-control-plane bash
```

### Access Worker Nodes

```bash
# Worker 1
docker exec -it cka-practice-worker bash

# Worker 2
docker exec -it cka-practice-worker2 bash
```

## Important Kubernetes Files (CKA Exam)

Once inside a node, you can access these critical files:

### Control Plane Node

```bash
# Kubernetes admin config (kubeconfig)
cat /etc/kubernetes/admin.conf

# Static pod manifests (API server, controller manager, scheduler, etcd)
ls -la /etc/kubernetes/manifests/

# View specific manifests
cat /etc/kubernetes/manifests/kube-apiserver.yaml
cat /etc/kubernetes/manifests/kube-controller-manager.yaml
cat /etc/kubernetes/manifests/kube-scheduler.yaml
cat /etc/kubernetes/manifests/etcd.yaml

# Kubelet configuration
cat /var/lib/kubelet/config.yaml

# Check kubelet service status
systemctl status kubelet

# View kubelet logs
journalctl -u kubelet -n 50
```

### Worker Nodes

```bash
# Kubelet configuration
cat /var/lib/kubelet/config.yaml

# Check kubelet service status
systemctl status kubelet

# View kubelet logs
journalctl -u kubelet -n 50

# Container runtime config
crictl ps
crictl pods
```

## Common CKA Practice Tasks

### 1. Kubeconfig Management

```bash
# On your local machine
kubectl config view
kubectl config get-contexts
kubectl config use-context cka-practice

# Inside control plane node
export KUBECONFIG=/etc/kubernetes/admin.conf
kubectl get nodes
```

### 2. Static Pods

```bash
# Access control plane
docker exec -it cka-practice-control-plane bash

# Navigate to manifests directory
cd /etc/kubernetes/manifests/

# Create a static pod (example)
cat > static-pod.yaml <<EOF
apiVersion: v1
kind: Pod
metadata:
  name: static-nginx
spec:
  containers:
  - name: nginx
    image: nginx
EOF

# Pod will automatically be created by kubelet
```

### 3. Kubelet Troubleshooting

```bash
# Access any node
docker exec -it cka-practice-worker bash

# Check kubelet status
systemctl status kubelet

# View kubelet logs
journalctl -u kubelet --no-pager -n 100

# Restart kubelet
systemctl restart kubelet
```

### 4. Certificate Management

```bash
# Inside control plane node
cd /etc/kubernetes/pki/

# View certificates
ls -la
openssl x509 -in apiserver.crt -text -noout
```

## Useful kubectl Commands

```bash
# Check cluster info
kubectl cluster-info
kubectl get nodes -o wide

# Check system pods
kubectl get pods -n kube-system

# Describe nodes
kubectl describe node cka-practice-control-plane
kubectl describe node cka-practice-worker

# Check component status
kubectl get componentstatuses

# View events
kubectl get events --all-namespaces --sort-by='.lastTimestamp'
```

## Tips for CKA Practice

1. **Practice with `kubectl` imperative commands** - They're faster than writing YAML
   ```bash
   kubectl run nginx --image=nginx
   kubectl create deployment nginx --image=nginx --replicas=3
   kubectl expose deployment nginx --port=80 --type=NodePort
   ```

2. **Use kubectl aliases** (set these in your shell):
   ```bash
   alias k=kubectl
   alias kgp='kubectl get pods'
   alias kgn='kubectl get nodes'
   ```

3. **Practice editing resources**:
   ```bash
   kubectl edit pod <pod-name>
   kubectl edit deployment <deployment-name>
   ```

4. **Learn to use --dry-run and -o yaml**:
   ```bash
   kubectl run nginx --image=nginx --dry-run=client -o yaml > pod.yaml
   kubectl create deployment nginx --image=nginx --dry-run=client -o yaml > deployment.yaml
   ```

5. **Practice switching contexts** (important in exam):
   ```bash
   kubectl config use-context <context-name>
   ```

## Troubleshooting

### Cluster won't start
```bash
# Check Docker is running
docker ps

# Delete and recreate
python kind-cleanup.py
python kind-setup.py
```

### Can't connect to cluster
```bash
# Check cluster exists
kind get clusters

# Re-export kubeconfig
kind export kubeconfig --name cka-practice

# Verify connection
kubectl cluster-info
```

### Nodes showing NotReady
```bash
# Wait a bit - nodes take time to initialize
kubectl get nodes --watch

# Check node details
kubectl describe node <node-name>
```

## Files in This Repository

- [kind-setup.py](kind-setup.py) - Setup script to create the cluster
- [kind-cleanup.py](kind-cleanup.py) - Cleanup script to remove cluster and Docker resources
- [kind-config.yaml](kind-config.yaml) - Kind cluster configuration
- [README.md](README.md) - This file

## Additional Resources

- [Kind Documentation](https://kind.sigs.k8s.io/)
- [CKA Exam Curriculum](https://github.com/cncf/curriculum)
- [Kubernetes Official Documentation](https://kubernetes.io/docs/)
- [kubectl Cheat Sheet](https://kubernetes.io/docs/reference/kubectl/cheatsheet/)

## License

Free to use for educational purposes.
