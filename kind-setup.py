#!/usr/bin/env python3
import subprocess
import os

def run_command(cmd, description):
    """Run shell command and print output"""
    print(f"\n{description}...")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding='utf-8', errors='replace')
        print(result.stdout)
        if result.stderr:
            print(result.stderr)
        return result.returncode == 0
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    print("=" * 50)
    print("Kind Cluster Setup for CKA Practice")
    print("=" * 50)
    
    # Create config if doesn't exist
    config_file = "kind-config.yaml"
    if not os.path.exists(config_file):
        print(f"\nCreating {config_file}...")
        config = """kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
nodes:
- role: control-plane
- role: worker
- role: worker
"""
        with open(config_file, 'w') as f:
            f.write(config)
    
    # Create cluster
    if not run_command(
        f"kind create cluster --name cka-practice --config {config_file}",
        "Creating cluster 'cka-practice'"
    ):
        print("\n✗ Cluster creation failed!")
        return
    
    # Verify nodes
    run_command("kubectl get nodes", "Verifying cluster nodes")
    
    print("\n✓ Setup complete! Ready for CKA practice.")

if __name__ == "__main__":
    main()