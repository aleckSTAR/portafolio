import os
import django
os.environ['DJANGO_SETTINGS_MODULE'] = 'ia_portafolio.settings'
django.setup()

from django.contrib.auth.models import User
from automations.models import Profile

# Create a user if it doesn't exist
username = 'jeison_alexis'
email = 'menesesmosquera224@gmail.com'

user, created = User.objects.get_or_create(
    username=username,
    defaults={
        'email': email,
        'first_name': 'Jeison',
        'last_name': 'Sanchez Ante',
    }
)

if created:
    print('[OK] Usuario creado: ' + username)
else:
    print('[INFO] Usuario ya existe: ' + username)

# Now create the Profile linked to this User
profile, created = Profile.objects.get_or_create(
    usuario=user,
    defaults={
        'nombre_completo': 'JEISON ALEXIS SÁNCHEZ ANTE',
        'titulo_especialidad': 'Estudiante de Ingeniería en Informática / Software (2.º Año) • Soporte Técnico TI & Mantenimiento de Hardware',
        'frase_presentacion': 'Estudiante de segundo año de Ingeniería en Informática / Software en INACAP, con sólidos conocimientos prácticos en soporte técnico computacional, formateo y restauración de equipos, instalación de sistemas operativos multiplataforma (Windows, Linux y macOS) y diagnóstico de fallas de hardware y software. Experiencia en ensamblaje de PC, mantenimiento térmico preventivo, bases de datos MySQL y desarrollo web asistido por IA. Orientado a la resolución ágil de incidencias, atención cordial a usuarios y trabajo responsable en Mesa de Ayuda (Help Desk) o soporte en terreno.',
        'descripcion_sobre_mi': 'Estudiante de Ingeniería en Informática con experiencia en soporte técnico, mantenimiento de hardware y desarrollo web. Certificado en Infraestructura TI Segura y Desarrollador Full Stack por INACAP.',
        'intereses_tecnologicos': 'Sistemas operativos (Windows, Linux, macOS), hardware y mantenimiento, soporte técnico TI, bases de datos MySQL, desarrollo web (Python, Django, HTML/CSS/JS), IA aplicada al desarrollo',
        'objetivos_profesionales': 'Convertirse en desarrollador full stack profesional especializado en soluciones tecnológicas integradas, liderar equipos de soporte TI o desarrollar aplicaciones innovadoras que impacten positivamente',
        'github': 'https://github.com/aleckSTAR',
        'linkedin': '',
        'enlace_extra': '',
    }
)

if created:
    print('[OK] Perfil creado exitosamente!')
    print('[OK] Nombre: ' + profile.nombre_completo)
    print('[OK] Usuario: ' + profile.usuario.username)
    print('[OK] Correo: ' + profile.correo_electronico)
else:
    print('[INFO] El perfil ya existía')