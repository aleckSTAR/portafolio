@echo off
cd E:\proyecto\ia_portafolio
E:\proyecto\ia_portafolio\.venv\Scripts\python manage.py shell -c "from automations.models import Profile; p = Profile.objects.first(); print('Profile:', p.usuario.username if p else 'None', p.nombre_completo[:20] if p else 'None'); users = __import__('django.contrib.auth.models').User.objects.all(); print('Users:', [u.username for u in users])"