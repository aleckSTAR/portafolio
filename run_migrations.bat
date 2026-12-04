@echo off
cd E:\proyecto\ia_portafolio
.\.venv\Scripts\python manage.py makemigrations automations --no-input
echo.
echo --- Now running migrate ---
.\.venv\Scripts\python manage.py migrate --no-input
echo.
echo --- Now running check ---
.\.venv\Scripts\python manage.py check
echo.
echo --- Now running initial data command ---
.\.venv\Scripts\python manage.py initial_data
pause