@echo off
cd E:\proyecto\ia_portafolio
E:\proyecto\ia_portafolio\.venv\Scripts\python manage.py runserver 127.0.0.1:8000 &
echo Servidor iniciando en http://127.0.0.1:8000
echo Presiona Ctrl+C para detener o espera 5 segundos
timeout /t 5 >nul
echo.
echo -----------------------------------------------------------------
echo Probando página principal...
curl -s http://127.0.0.1:8000/ | find "Portafolio" >nul && echo "Página OK" || echo "Verificando manualmente..."
echo -----------------------------------------------------------------
echo Panel admin: http://127.0.0.1:8000/admin
echo -----------------------------------------------------------------
timeout /t 10 >nul
taskkill /f /im python.exe 2>nul
echo Servidor detenido