@echo off
cd E:\proyecto\ia_portafolio
echo Iniciando servidor Django en segundo plano...
timeout /t 2 /nobreak >nul
start "DjangoServer" cmd /c "E:\proyecto\ia_portafolio\.venv\Scripts\python manage.py runserver 127.0.0.1:8000"
timeout /t 3 /nobreak >nul
echo Abriendo http://127.0.0.1:8000 en navegador predeterminado...
start "" "http://127.0.0.1:8000"
timeout /t 8 /nobreak >nul
echo.
Cerrando servidor...
taskkill /f /im python.exe 2>nul
echo Servidor detenido.