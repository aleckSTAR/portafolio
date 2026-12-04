@echo off
cd E:\proyecto\ia_portafolio
python manage.py shell -c "from automations.models import SkillCategory, Project; 
cats = ['Lenguajes de programación', 'Desarrollo web', 'Bases de datos', 'Herramientas y tecnologías', 'Otras competencias']; 
SkillCategory.objects.bulk_create([SkillCategory(nombre=c) for c in cats if not SkillCategory.objects.filter(nombre=c).exists()]); 
Project.objects.get_or_create(titulo='Portafolio Personal', defaults={'descripcion': 'Portafolio web', 'tecnologias': 'Python, Django', 'fecha': '2024-01-15', 'is_placeholder': True}); 
Project.objects.get_or_create(titulo='Sistema Gestión Tareas', defaults={'descripcion': 'App CRUD', 'tecnologias': 'Python, Django, SQLite', 'fecha': '2023-11-20', 'is_placeholder': True}); 
echo Datos insertados exitosamente"