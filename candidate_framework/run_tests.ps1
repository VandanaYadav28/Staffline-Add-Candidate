# Run Tests Script for Candidate Framework
# Usage: .\run_tests.ps1

Write-Host "="*70 -ForegroundColor Cyan
Write-Host "Candidate Management Test Automation Framework" -ForegroundColor Cyan
Write-Host "="*70 -ForegroundColor Cyan

# Check if virtual environment exists
if (-Not (Test-Path "venv")) {
    Write-Host "`nCreating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
}

# Activate virtual environment
Write-Host "`nActivating virtual environment..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"

# Install dependencies
Write-Host "`nInstalling dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt

# Run tests
Write-Host "`n`nRunning tests..." -ForegroundColor Green
Write-Host "="*70 -ForegroundColor Green

pytest tests/ui_tests/test_add_candidate.py -v --html=test_reports/report.html --self-contained-html

Write-Host "`n="*70 -ForegroundColor Green
Write-Host "Tests completed! Check test_reports/ for HTML report" -ForegroundColor Green
Write-Host "="*70 -ForegroundColor Green
