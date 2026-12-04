import os
import django
os.environ['DJANGO_SETTINGS_MODULE'] = 'ia_portafolio.settings'
django.setup()
from automations.models import Profile
try:
    p = Profile.objects.get(nombre_completo='JEISON ALEXIS SANCHEZ ANTE')
    print('Profile nombre:', p.nombre_completo)
    print('Profile correo:', p.correo_electronico)
    print('Profile github:', p.github)
    print('Profile titulo:', p.titulo_especialidad)
    print('Profile user:', p.usuario.username)
except Exception as e:
    print('Error:', e)