#!/bin/bash
# Run tests inside Docker container

echo "========================================"
echo "  Running SpectraGenius Pro Tests"
echo "========================================"

# Run pytest with coverage
docker-compose exec web pytest tests/ -v --tb=short

echo ""
echo "Tests complete!"
