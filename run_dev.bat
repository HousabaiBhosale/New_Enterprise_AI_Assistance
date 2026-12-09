@echo off
title ResolveX - Enterprise AI Assistant Launcher
echo ============================================================
echo Starting ResolveX Enterprise AI Assistant...
echo ============================================================

echo [1/2] Launching Backend Server (FastAPI + Uvicorn)...
start "ResolveX Backend (FastAPI)" cmd /k "cd /d %~dp0backend && venv\Scripts\activate && python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000"

echo [2/2] Launching Frontend Server (Vite + React)...
start "ResolveX Frontend (Vite)" cmd /k "cd /d %~dp0frontend && npm run dev"

echo.
echo ============================================================
echo Servers started successfully!
echo   - Web UI:       http://localhost:5173
echo   - Backend API:  http://localhost:8000
echo   - Swagger Docs: http://localhost:8000/docs
echo ============================================================
echo Default Accounts:
echo   - Admin:      admin@enterprise.com   / password123
echo   - HR Manager: hr@enterprise.com      / password123
echo   - Sales:      sales@enterprise.com   / password123
echo   - Support:    support@enterprise.com / password123
echo   - Employee:   employee@enterprise.com / password123
echo ============================================================
