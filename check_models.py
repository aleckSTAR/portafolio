import os
import django
os.environ['DJANGO_SETTINGS_MODULE'] = 'ia_portafolio.settings'
django.setup()

from automations.models import *

print("=== Profile fields ===")
for f in Profile._meta.fields:
    print(f"  {f.name}: {f.get_internal_type()}")

print("\n=== SkillCategory fields ===")
for f in SkillCategory._meta.fields:
    print(f"  {f.name}: {f.get_internal_type()}")

print("\n=== Skill fields ===")
for f in Skill._meta.fields:
    print(f"  {f.name}: {f.get_internal_type()}")

print("\n=== Project fields ===")
for f in Project._meta.fields:
    print(f"  {f.name}: {f.get_internal_type()}")

print("\n=== Education fields ===")
for f in Education._meta.fields:
    print(f"  {f.name}: {f.get_internal_type()}")

print("\n=== ContactMessage fields ===")
for f in ContactMessage._meta.fields:
    print(f"  {f.name}: {f.get_internal_type()}")