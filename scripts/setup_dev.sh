#!/bin/bash
# Development Environment Setup Script
# Run: chmod +x setup_dev.sh && ./setup_dev.sh

echo "=========================================="
echo "AI Warehouse Optimization - Dev Setup"
echo "=========================================="

# Create Python virtual environment
echo "[1/4] Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install AI dependencies
echo "[2/4] Installing AI dependencies..."
pip install -r ai_services/requirements.txt

# Install test dependencies
echo "[3/4] Installing test dependencies..."
pip install pytest pytest-cov requests

# Start Docker services
echo "[4/4] Starting Docker services..."
cd docker
docker-compose up -d
cd ..

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Activate venv: source venv/bin/activate"
echo "2. Access Odoo: http://localhost:8069"
echo "3. Run AI service: cd ai_services && python main.py"
echo "4. Run tests: pytest tests/ -v"
