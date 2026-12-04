from django.core.management.base import BaseCommand
from automations.models import SkillCategory, Skill, Project


class Command(BaseCommand):
    help = 'Crea categorías de habilidades iniciales y proyectos provisionales'

    def handle(self, *args, **options):
        # Crear las 5 categorías de habilidades solicitadas
        categorias_nombres = [
            "Lenguajes de programación",
            "Desarrollo web",
            "Bases de datos",
            "Herramientas y tecnologías",
            "Otras competencias",
        ]

        categorias = []
        for i, nombre in enumerate(categorias_nombres):
            categoria, created = SkillCategory.objects.get_or_create(
                nombre=nombre,
                defaults={'orden': i}
            )
            categorias.append(categoria)
            if created:
                self.stdout.write(f'Categoría creada: {nombre}')
            else:
                self.stdout.write(f'Categoría ya existía: {nombre}')

        # Habilidades asociadas a cada categoría
        habilidades_data = {
            "Lenguajes de programación": [
                ("Python", "Avanzado"),
                ("JavaScript", "Avanzado"),
                ("TypeScript", "Intermedio"),
            ],
            "Desarrollo web": [
                ("Django", "Avanzado"),
                ("React", "Intermedio"),
                ("HTML5/CSS3", "Avanzado"),
            ],
            "Bases de datos": [
                ("PostgreSQL", "Avanzado"),
                ("SQLite", "Avanzado"),
                ("MySQL", "Intermedio"),
            ],
            "Herramientas y tecnologías": [
                ("Docker", "Intermedio"),
                ("Git", "Avanzado"),
                ("CI/CD", "Principiante"),
            ],
            "Otras competencias": [
                ("Arquitectura de Software", "Intermedio"),
                ("Testing", "Intermedio"),
                ("API REST", "Avanzado"),
            ],
        }

        for categoria_obj in categorias:
            nombre_cat = str(categoria_obj)
            if nombre_cat in habilidades_data:
                for i, (nombre_h, nivel) in enumerate(habilidades_data[nombre_cat]):
                    Skill.objects.get_or_create(
                        categoria=categoria_obj,
                        nombre=nombre_h,
                        defaults={'nivel': nivel, 'orden': i}
                    )
                self.stdout.write(f'Habilidades añadidas en {nombre_cat}')

        # Proyectos provisionales marcados como ejemplo
        proyectos_data = [
            {
                "titulo": "Portafolio Personal",
                "descripcion": "Sitio web portafolio presentado como ejemplo",
                "tecnologias": "Python, Django, HTML5, CSS3, JavaScript",
                "fecha": "2024-01-15",
                "enlace_github": "https://github.com/username/portafolio",
                "enlace_demo": "",
                "orden": 0,
            },
            {
                "titulo": "API de Tareas",
                "descripcion": "API de gestión de tareas con Django REST Framework",
                "tecnologias": "Python, Django REST Framework, SQLite",
                "fecha": "2024-03-10",
                "enlace_github": "https://github.com/username/api-tareas",
                "enlace_demo": "",
                "orden": 1,
            },
        ]

        for i, pdatos in enumerate(proyectos_data):
            proyecto, created = Project.objects.get_or_create(
                titulo=pdatos["titulo"],
                defaults={
                    "descripcion": pdatos["descripcion"],
                    "tecnologias": pdatos["tecnologias"],
                    "fecha": pdatos["fecha"],
                    "enlace_github": pdatos["enlace_github"],
                    "enlace_demo": pdatos["enlace_demo"],
                    "is_placeholder": True,
                    "orden": pdatos["orden"] + i,
                }
            )
            if created:
                self.stdout.write(f'Proyecto de ejemplo creado: {proyecto.titulo}')
            else:
                self.stdout.write(f'Proyecto ya existía: {proyecto.titulo}')

        self.stdout.write(
            self.style.SUCCESS(
                'Datos iniciales configurados correctamente.\n'
                '• 5 categorías de habilidades creadas\n'
                '• Habilidades asociadas con niveles\n'
                '• 2 proyectos provisionales marcados como [Proyecto de ejemplo - Reemplacer]\n'
                '• Ejecute `python manage.py migrate` si aún no ha hecho migraciones'
            )
        )