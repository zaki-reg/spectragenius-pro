# Run tests inside Docker container

Write-Host "========================================"
Write-Host "  Running SpectraGenius Pro Tests"
Write-Host "========================================"

# Run pytest with coverage
docker-compose exec web pytest tests/ -v --tb=short

Write-Host ""
Write-Host "Tests complete!"
