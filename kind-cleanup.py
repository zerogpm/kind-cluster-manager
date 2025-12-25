#!/usr/bin/env python3
import subprocess
import sys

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
    print("Kind Cluster Cleanup")
    print("=" * 50)
    
    # Delete all Kind clusters
    run_command("kind delete clusters --all", "Deleting all Kind clusters")
    
    # Clean up dangling/untagged images
    print("\nChecking for dangling images...")
    result = subprocess.run(
        'docker images --filter "dangling=true" -q',
        shell=True, capture_output=True, text=True, encoding='utf-8', errors='replace'
    )
    dangling_images = [img for img in result.stdout.strip().split('\n') if img]

    if dangling_images:
        print(f"Found {len(dangling_images)} dangling/untagged image(s)")
        run_command('docker image prune -f', "Removing dangling images")
    else:
        print("No dangling images found")

    # Clean up dangling volumes
    print("\nChecking for dangling volumes...")
    result = subprocess.run(
        'docker volume ls --filter "dangling=true" -q',
        shell=True, capture_output=True, text=True, encoding='utf-8', errors='replace'
    )
    dangling_volumes = [vol for vol in result.stdout.strip().split('\n') if vol]

    if dangling_volumes:
        print(f"Found {len(dangling_volumes)} dangling volume(s)")
        run_command('docker volume prune -f', "Removing dangling volumes")
    else:
        print("No dangling volumes found")

    # Ask about image cleanup
    response = input("\nRemove cached Kind images? (saves ~1GB, slower next time) [y/N]: ")

    if response.lower() == 'y':
        print("\nRemoving Kind node images...")
        # Get Kind images
        result = subprocess.run(
            'docker images --filter=reference="kindest/node:*" --format "{{.Repository}}:{{.Tag}}"',
            shell=True, capture_output=True, text=True, encoding='utf-8', errors='replace'
        )
        images = result.stdout.strip().split('\n')

        for image in images:
            if image:
                run_command(f"docker rmi {image}", f"Removing {image}")
    
    # Show remaining resources
    print("\n" + "=" * 50)
    print("Remaining Docker Resources")
    print("=" * 50)
    run_command("docker ps -a", "Containers")
    run_command("docker images", "Images")
    
    print("\n✓ Cleanup complete!")

if __name__ == "__main__":
    main()