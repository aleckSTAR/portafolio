import os
import sys
import argparse
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from automations.multiagent_engine import ejecutar_flujo_multiagente


class Command(BaseCommand):
    help = "Ejecuta el flujo multiagente de IA para completar un proyecto o tarea."

    def add_arguments(self, parser):
        parser.add_argument(
            "objetivo",
            type=str,
            help="Descripción del proyecto o tarea que los agentes deben completar",
        )
        parser.add_argument(
            "--max-iteraciones",
            type=int,
            default=6,
            help="Número máximo de iteraciones del bucle de colaboración (default: 6)",
        )
        parser.add_argument(
            "--demo",
            action="store_true",
            help="Ejecutar en modo demo sin necesidad de API key",
        )

    def handle(self, *args, **options):
        objetivo = options["objetivo"]
        max_iter = options["max_iteraciones"]
        demo_mode = options["demo"]

        if not objetivo.strip():
            raise CommandError("El argumento 'objetivo' es requerido y no puede estar vacío.")

        # Set demo mode via env var if --demo flag is used
        if demo_mode:
            os.environ["AI_API_KEY"] = "demo-key"
            os.environ["AI_API_PROVIDER"] = "openai"

        self.stdout.write(
            self.style.SUCCESS(
                f"\n=== Motor Multiagente IA ==="
                f"\nObjetivo: {objetivo}"
                f"\nModo: {'Demo' if demo_mode else 'API Real'}"
                f"\nMax iteraciones: {max_iter}"
                f"\n============================\n"
            )
        )

        try:
            resultado = ejecutar_flujo_multiagente(objetivo, max_iteraciones=max_iter)

            self.stdout.write(
                self.style.SUCCESS(
                    f"\n=== RESULTADO ===\n"
                    f"Estado: {resultado['status']}\n"
                    f"Bitácora: {resultado['bitacora_path']}\n"
                    f"Iteraciones realizadas: {resultado['iteraciones_realizadas']}\n"
                    f"Objetivo: {resultado['objetivo']}\n"
                    f"============================\n"
                )
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f"\nError durante la ejecución: {e}\n")
            )
            raise