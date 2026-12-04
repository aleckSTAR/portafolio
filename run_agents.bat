@echo off
title Motor Multiagente IA - Ejecutor
cd /d "%~dp0"

if not exist venv (
    echo.
    echo ERROR: No se encuentra el entorno virtual 'venv'
    echo 1. Crea uno: python -m venv venv
    echo 2. Actívalo: venv\Scripts\activate
    pause
    exit /b 1
)

call venv\Scripts\activate

REM --- USO ---
REM Si arrastras un archivo o escribes el objetivo entre comillas, se usará automáticamente.
REM Ejemplo: run_agents.bat "Crear un API de cálculo en Django"
if "%~1"=="" (
    echo.
    echo ===== Motor Multiagente IA =====
    echo.
    echo USO: Arrastra un archivo de texto con tu objetivo o escribe:
    echo run_agents.bat "Tu objetivo aquí"
    echo.
    pause
    exit /b 1
)

set GOAL=%~1

echo.
echo === Iniciando agentes IA con Gemini Pro ===
echo Objetivo: %GOAL%
python manage.py run_agents "%GOAL%"
echo.
echo === Sesión completada ===
pause >nul