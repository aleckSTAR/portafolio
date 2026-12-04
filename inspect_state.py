import os
import django
os.environ['DJANGO_SETTINGS_MODULE'] = 'ia_portafolio.settings'
django.setup()

from automations.models import Profile, SkillCategory, Skill, Project, Education, ContactMessage

print('=== PERFILES ===')
for p in Profile.objects.all():
    print(f'  {p.nombre_completo} | {p.correo_electronico} | GitHub: {p.github}')

print()
print('=== CATEGORÍAS HABILIDADES ===')
for c in SkillCategory.objects.all():
    print(f'  {c.nombre}')
    for s in Skill.objects.filter(categoria=c):
        print(f'    - {s.nombre} ({s.nivel})')

print()
print('=== PROYECTOS ===')
for p in Project.objects.all():
    print(f'  {p.titulo} | is_placeholder={p.is_placeholder} | tecnologias: {p.tecnologias_lista()}')

print()
print('=== EDUCACIÓN ===')
for e in Education.objects.all():
    print(f'  {e.institucion} - {e.carrera_especialidad} ({e.fecha_inicio})')

print()
print('=== CONTACTOS ===')
for c in ContactMessage.objects.all():
    print(f'  {c.nombre} - {c.asunto}')