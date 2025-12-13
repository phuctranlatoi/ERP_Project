#!/usr/bin/env python3
"""
Test Runner Script
Owner: M3 - Phát Vĩnh
"""
import subprocess
import sys
import os
from pathlib import Path

def install_requirements():
    """Install test requirements."""
    print("📦 Installing test requirements...")
    try:
        subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ], check=True, cwd=Path(__file__).parent)
        print("✅ Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False

def run_unit_tests():
    """Run unit tests."""
    print("\n🧪 Running Unit Tests...")
    try:
        result = subprocess.run([
            sys.executable, "-m", "pytest", "unit/", "-v", "--tb=short"
        ], cwd=Path(__file__).parent)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Failed to run unit tests: {e}")
        return False

def run_integration_tests():
    """Run integration tests."""
    print("\n🔗 Running Integration Tests...")
    try:
        result = subprocess.run([
            sys.executable, "-m", "pytest", "integration/", "-v", "--tb=short"
        ], cwd=Path(__file__).parent)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Failed to run integration tests: {e}")
        return False

def run_e2e_tests():
    """Run E2E tests."""
    print("\n🎯 Running E2E Tests...")
    try:
        result = subprocess.run([
            sys.executable, "-m", "pytest", "e2e/", "-v", "--tb=short"
        ], cwd=Path(__file__).parent)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Failed to run E2E tests: {e}")
        return False

def run_all_tests():
    """Run all tests."""
    print("\n🚀 Running All Tests...")
    try:
        result = subprocess.run([
            sys.executable, "-m", "pytest", ".", "-v", "--tb=short"
        ], cwd=Path(__file__).parent)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Failed to run all tests: {e}")
        return False

def run_with_coverage():
    """Run tests with coverage report."""
    print("\n📊 Running Tests with Coverage...")
    try:
        result = subprocess.run([
            sys.executable, "-m", "pytest", ".", 
            "--cov=../ai_services", 
            "--cov-report=html", 
            "--cov-report=term",
            "-v"
        ], cwd=Path(__file__).parent)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Failed to run coverage tests: {e}")
        return False

def main():
    """Main test runner."""
    print("🎯 AI Warehouse Management - Test Runner")
    print("=" * 50)
    
    if len(sys.argv) < 2:
        print("Usage: python run_tests.py [command]")
        print("Commands:")
        print("  install    - Install test requirements")
        print("  unit       - Run unit tests")
        print("  integration- Run integration tests")
        print("  e2e        - Run E2E tests")
        print("  all        - Run all tests")
        print("  coverage   - Run tests with coverage")
        return
    
    command = sys.argv[1].lower()
    
    if command == "install":
        install_requirements()
    elif command == "unit":
        run_unit_tests()
    elif command == "integration":
        run_integration_tests()
    elif command == "e2e":
        run_e2e_tests()
    elif command == "all":
        run_all_tests()
    elif command == "coverage":
        run_with_coverage()
    else:
        print(f"❌ Unknown command: {command}")

if __name__ == "__main__":
    main()