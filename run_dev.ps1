Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "Starting ResolveX Enterprise AI Assistant..." -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan

Write-Host "[1/2] Launching Backend Server (FastAPI + Uvicorn)..." -ForegroundColor Yellow
Start-Process cmd.exe -ArgumentList "/k cd /d `"$PSScriptRoot\backend`" && call venv\Scripts\activate.bat && python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000"

Write-Host "[2/2] Launching Frontend Server (Vite + React)..." -ForegroundColor Yellow
Start-Process cmd.exe -ArgumentList "/k cd /d `"$PSScriptRoot\frontend`" && npm run dev"

Write-Host ""
Write-Host "============================================================" -ForegroundColor Green
Write-Host "Servers started in dedicated terminal windows!" -ForegroundColor Green
Write-Host "  - Web UI:       http://localhost:5173" -ForegroundColor White
Write-Host "  - Backend API:  http://localhost:8000" -ForegroundColor White
Write-Host "  - Swagger Docs: http://localhost:8000/docs" -ForegroundColor White
Write-Host "============================================================" -ForegroundColor Green
Write-Host "Default Accounts:" -ForegroundColor Magenta
Write-Host "  - Admin:      admin@enterprise.com   / password123"
Write-Host "  - HR Manager: hr@enterprise.com      / password123"
Write-Host "  - Sales:      sales@enterprise.com   / password123"
Write-Host "  - Support:    support@enterprise.com / password123"
Write-Host "  - Employee:   employee@enterprise.com / password123"
Write-Host "============================================================" -ForegroundColor Magenta
