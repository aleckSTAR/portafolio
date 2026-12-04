#!/usr/bin/env python
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ia_portafolio.settings')

# Configurar Django
sys.path.insert(0, r'E:\proyecto\ia_portafolio')
sys.path.insert(0, r'E:\proyecto\ia_portafolio\ia_portafolio')

django.setup()

# Import models after Django setup
from automations.models import SkillCategory, Project

# Crear 5 categorías de habilidades
categorias = [
    'Lenguajes de programación',
    'Desarrollo web', 
    'Bases de datos',
    'Herramientas y tecnologías',
    'Otras competencias'
]
for cat in categorias:
    c, created = SkillCategory.objects.get_or_create(nombre=cat)
    if created:
        print(f'Categoría creada: {cat}')
    else:
        print(f'Categoría ya existía: {cat}')

# Crear 2 proyectos provisionales con is_placeholder=True
proyectos = [
    {
        'titulo': 'Portafolio Personal',
        'descripcion': 'Portafolio web personal desarrollado con Django',
        'tecnologias': 'Python, Django, HTML, CSS, JavaScript',
        'fecha': '2024-01-15',
        'enlace_github': 'https://github.com/',
        'is_placeholder': True,
    },
    {
        'titulo': 'Sistema de Gestión de Tareas',
        'descripcion': 'Aplicación CRUD para gestión de tareas pendientes',
        'tecnologias': 'Python, Django, SQLite, Bootstrap',
        'fecha': '2023-11-20',
        'enlace_github': 'https://github.com/',
        'is_placeholder': True,
    },
]
for p in proyectos:
    proj, created = Project.objects.get_or_create(
        titulo=p['titulo'],
        defaults={k: v for k, v in p.items() if k != 'titulo'}
    )
    if created:
        print(f'Proyecto creado: {proj.titulo}')
    else:
        print(f'Proyecto ya existía: {proj.titulo}')

print('\n¡Datos iniciales cargados exitosamente!')