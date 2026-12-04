@echo off
title Portafolio IA - Jeison Alexis Sánchez Ante
cd E:\proyecto\ia_portafolio
cls
echo.
echo ============================================================================
echo  PORTAFOLIO IA - Jeison Alexis Sánchez Ante
echo ============================================================================
echo.
echo  UBICACIÓN: E:\proyecto\ia_portafolio\
echo.
echo  ESTADO ACTUAL:
echo  -------------
echo  ✅ Perfil Jeison Alexis Sánchez Ante cargado
echo  ✅ 5 categorías de habilidades + 14 habilidades
echo  ✅ 2 proyectos provisionales (ejemplos)
echo  ✅ Educación INACAP + 3 certificaciones
echo  ✅ Landing page tema oscuro
echo.
echo  ============================================================================
echo  COMANDOS RÁPIDOS:
echo  -------------
echo.
echo  1. LEVANTAR SERVIDOR:
echo     .venv\Scripts\python manage.py runserver
echo.
echo  2. PANEL ADMINISTRADOR:
echo     http://127.0.0.1:8000/admin
echo.
echo  3. CREAR SUPERUSUARIO (primera vez):
echo     .venv\Scripts\python manage.py createsuperuser
echo.
echo  4. VER ESTADO ACTUAL:
        type PROYECTO_ACTUAL.txt
echo.
echo  5. CERRAR SERVER:
        taskkill /f /im python.exe 2>nul
echo.
echo  ============================================================================
echo  PROXIMOS PASOS:
echo  -------------
echo  - Agregar páginas que tienes pendientes en /admin → Proyectos
echo  - Completar datos personales (correo, LinkedIn, foto, CV)
echo  - Marcar proyectos como is_placeholder=False cuando los tengas
echo  - Subir imágenes y archivos reales
echo.
echo ============================================================================
echo  PARA SABER MÁS:
echo  -------------
echo  Ver PROYECTO_ACTUAL.txt para el estado detallado.
echo.
echo ============================================================================
pause