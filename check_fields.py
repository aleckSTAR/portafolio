import os
import django
os.environ['DJANGO_SETTINGS_MODULE'] = 'ia_portafolio.settings'
django.setup()
from automations.models import Profile
fields = [f.name for f in Profile._meta.fields]
print("Profile fields:", fields)
# Check which fields have null/blank
for f in Profile._meta.fields:
    print(f"  {f.name}: {f.get_internal_type()}, null={f.null}, blank={f.blank}, default={f.default}")