@echo off
cd E:\proyecto\ia_portafolio
E:\proyecto\ia_portafolio\.venv\Scripts\python manage.py migrate
echo.
echo --- Check after migrate ---
E:\proyecto\ia_portafolio\.venv\Scripts\python manage.py check
pause