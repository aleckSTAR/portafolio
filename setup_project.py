#!/usr/bin/env python
import os
import sys

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ia_portafolio.settings')

import django
django.setup()

# 1. Crear directorio static si no existe
static_dir = os.path.join(os.path.dirname(__file__), 'ia_portafolio', 'static')
if not os.path.exists(static_dir):
    os.makedirs(static_dir)
    print(f"Creado directorio: {static_dir}")

# 2. Crear archivo .keep en static para evitar warning
keep_file = os.path.join(static_dir, '.keep')
if not os.path.exists(keep_file):
    with open(keep_file, 'w') as f:
        pass
    print(f"Creado archivo: {keep_file}")

# 3. Crear migraciones
from django.core.management import call_command
call_command('makemigrations', 'automations', verbosity=0)
print("Migraciones creadas exitosamente")

# 4. Aplicar migraciones
call_command('migrate', 'automations', verbosity=0)
print("Migraciones aplicadas exitosamente")

# 5. Crear categorías de habilidades iniciales
from automations.models import SkillCategory
categorias_nombres = [
    "Lenguajes de programación",
    "Desarrollo web", 
    "Bases de datos",
    "Herramientas y tecnologías",
    "Otras competencias"
]
for nombre in categorias_nombres:
    cat, created = SkillCategory.objects.get_or_create(nombre=nombre)
    if created:
        print(f"Creada categoría: {nombre}")
    else:
        print(f"Categoría ya existe: {nombre}")

# 6. Crear proyectos provisionales con is_placeholder=True
from automations.models import Project
proyectos_iniciales = [
    {
        "titulo": "Portafolio Personal",
        "descripcion": "Portafolio web personal desarrollado con Django",
        "tecnologias": "Python, Django, HTML, CSS, JavaScript",
        "fecha": "2024-01-15",
        "enlace_github": "https://github.com/",
        "enlace_demo": "",
        "is_placeholder": True,
    },
    {
        "titulo": "Sistema de Gestión de Tareas",
        "descripcion": "Aplicación CRUD para gestión de tareas pendientes",
        "tecnologias": "Python, Django, SQLite, Bootstrap",
        "fecha": "2023-11-20",
        "enlace_github": "https://github.com/",
        "enlace_demo": "",
        "is_placeholder": True,
    },
]
for proj_data in proyectos_iniciales:
    proj, created = Project.objects.get_or_create(
        titulo=proj_data["titulo"],
        defaults={
            "descripcion": proj_data["descripcion"],
            "tecnologias": proj_data["tecnologias"],
            "fecha": proj_data["fecha"],
            "enlace_github": proj_data["enlace_github"],
            "enlace_demo": proj_data["enlace_demo"],
            "is_placeholder": proj_data["is_placeholder"],
        }
    )
    if created:
        print(f"Proyecto creado: {proj.titulo}")
    else:
        print(f"Proyecto ya existe: {proj.titulo}")

# 7. Verificar todo está correcto
from django.core.management import call_command
call_command('check', verbosity=1)
print("\n¡Configuración completada exitosamente!")