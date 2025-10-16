#!/usr/bin/env python3
"""
SpectraGenius Pro Setup Script
Automates installation and configuration
"""

import subprocess
import sys
from pathlib import Path


def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70 + "\n")


def run_command(cmd, description):
    """Run shell command with error handling"""
    print(f"⏳ {description}...")
    try:
        subprocess.run(cmd, check=True, shell=True)
        print(f"✅ {description} completed successfully\n")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}\n")
        return False


def main():
    """Main setup procedure"""
    print_header("SpectraGenius Pro v2.0.0 Setup")

    # Check Python version
    if sys.version_info < (3, 7):
        print("❌ Python 3.7+ required")
        sys.exit(1)

    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected\n")

    # Install requirements
    if not run_command("pip install -r requirements.txt", "Installing Python packages"):
        sys.exit(1)

    # Create directories
    print("📁 Creating directories...")
    directories = ["app/static/uploads", "databases", "results", ".vscode"]

    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"   ✅ {directory}")

    print()

    # Create .gitkeep files
    Path("app/static/uploads/.gitkeep").touch()

    print_header("Setup Complete!")
    print("🚀 To start the application:")
    print("   python run.py")
    print("\n📚 Then visit: http://localhost:8000")
    print("\n🐳 For Docker:")
    print("   cd docker")
    print("   docker-compose up --build\n")


if __name__ == "__main__":
    main()
