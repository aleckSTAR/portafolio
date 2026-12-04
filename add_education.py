import os
import django
os.environ['DJANGO_SETTINGS_MODULE'] = 'ia_portafolio.settings'
django.setup()

from automations.models import Education

# Add Education - Formación Académica from CV
edu, created = Education.objects.get_or_create(
    institucion='IP INACAP, Sede Santiago Sur',
    defaults={
        'carrera_especialidad': 'Ingeniería en Informática / Software',
        'fecha_inicio': '2025-03-01',
        'fecha_fin': None,
        'descripcion': 'En curso - 2.º Año en Ingeniería en Informática / Software',
        'orden': 1,
    }
)

if created:
    print('[OK] Educación creada: ' + edu.institucion)
else:
    print('[INFO] Educación ya existía')

# Add another Education entry for Certificados Oficiales IP INACAP
edu2, created = Education.objects.get_or_create(
    institucion='IP INACAP',
    defaults={
        'carrera_especialidad': 'Certificaciones Oficiales',
        'fecha_inicio': '2025-01-01',
        'fecha_fin': '2026-12-31',
        'descripcion': 'Certificados: Infraestructura TI Segura, Desarrollador Full Stack, Desarrollo de Aplicaciones Iniciales',
        'orden': 2,
    }
)

if created:
    print('[OK] Certificados añadidos')
else:
    print('[INFO] Certificados ya existentes')

print('[ÉXITO] Información educativa añadida al sistema')