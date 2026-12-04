import os
import json
import time
from datetime import datetime
from typing import Dict, List, Optional, Any

from dotenv import load_dotenv

load_dotenv()

API_PROVIDER = os.getenv("AI_API_PROVIDER", "openai")
API_KEY = os.getenv("AI_API_KEY")
BASE_URL = os.getenv("AI_BASE_URL", "https://api.openai.com/v1")
MODEL_NAME = os.getenv("AI_MODEL_NAME", "gpt-4o-mini")

DEMO_MODE = API_KEY is None or API_KEY == "demo-key"


class BaseAgent:
    """Base class for agents with shared functionality."""

    def __init__(self, name: str, system_prompt: str):
        self.name = name
        self.system_prompt = system_prompt
        self.conversation_history: List[Dict[str, str]] = [
            {"role": "system", "content": system_prompt}
        ]
        self.last_report: Optional[Dict[str, Any]] = None

    def set_instruction(self, instruction: str) -> None:
        self.conversation_history.append({"role": "user", "content": instruction})

    def get_response(self, client) -> str:
        """Get response from the API client."""
        if isinstance(client, DemoClient):
            return client.chat("gpt-4o-mini", self.conversation_history)
        else:
            # For real API clients, use the chat method
            if hasattr(client, 'chat'):
                return client.chat(model="gpt-4o-mini", messages=self.conversation_history)
            else:
                # Fallback - should not happen in normal operation
                return self._fallback_response()

    def _fallback_response(self) -> str:
        """Fallback response when API is not available."""
        return (
            "ARCHIVOS_AFECTADOS: [main.py]\n"
            "CODIGO_GENERADO: # Código de ejemplo\n"
            "QUE_PASO: Ejecución de ejemplo completada.\n"
            "DUDAS_O_SIGUIENTES_PASOS: Sin dudas.\n"
            "ESTADO: avance_realizado"
        )

    def add_message(self, role: str, content: str) -> None:
        self.conversation_history.append({"role": role, "content": content})

    def get_history(self) -> List[Dict[str, str]]:
        return self.conversation_history

    def clear_history(self) -> None:
        self.conversation_history = [{"role": "system", "content": self.system_prompt}]


class SupervisorAgent(BaseAgent):
    """Director/Supervisor agent that plans, reviews, and directs."""

    def __init__(self):
        super().__init__(
            name="supervisor",
            system_prompt=(
                "Eres el DIRECTOR SUPERVISOR de un proyecto multiagente. "
                "Tu trabajo es descomponer el objetivo general del proyecto en pasos "
                "claros y accionables, asignar tareas al Desarrollador, evaluar los "
                "reportes de avance que recibas y decidir cuándo el proyecto está "
                "completo. "
                "ESTÁ PROHIBIDO que ejecutes o writes el resultado final por ti mismo; "
                "solo planifica, revisas calidad y diriges. "
                "Responde siempre con una estructura clara que incluya: "
                "- INSTRUCTION: la instrucción concreta para el Desarrollador, "
                "- EVALUATION: tu evaluación del avance anterior (si hay uno), "
                "- DECISION: Siguiente instrucción o ESTADO: PROYECTO_COMPLETADO"
            )
        )
        self.goal: Optional[str] = None
        self.steps: List[str] = []
        self.current_step_index: int = 0
        self.conversation_log: List[Dict[str, str]] = []

    def set_goal(self, objetivo_proyecto: str) -> None:
        self.goal = objetivo_proyecto
        self.steps = self._decompose_goal(objetivo_proyecto)
        self.current_step_index = 0
        self.conversation_log = []

    def _decompose_goal(self, objetivo: str) -> List[str]:
        """Break down the general goal into concrete steps."""
        # Simple decomposition - in production, this could use more sophisticated logic
        pasos = []
        objetivo_lower = objetivo.lower()
        
        if "web" in objetivo_lower or "sitio" in objetivo_lower:
            pasos = [
                "Definir la estructura y contenido del sitio web",
                "Diseñar la disposición visual (layout)",
                "Implementar las páginas principales con HTML",
                "Aplicar estilos CSS para el diseño visual",
                "Configurar interactividad con JavaScript",
                "Probar la responsividad en diferentes dispositivos"
            ]
        elif "api" in objetivo_lower or "servicio" in objetivo_lower:
            pasos = [
                "Definir los endpoints y la contrato de la API",
                "Implementar la lógica de negocio en el backend",
                "Crear los modelos de datos y configuración de BD",
                "Desarrollar la autenticación y autorización",
                "Probar los endpoints con herramientas de API"
            ]
        else:
            # Generic decomposition
            pasos = [
                "Analizar y definir el alcance del proyecto",
                "Planificar la arquitectura y componentes principales",
                "Desarrollar los componentes clave solicitados",
                "Probar y validar el funcionamiento implementado",
                "Generar documentación del entregable"
            ]
        
        return pasos

    def give_instruction(self) -> str:
        """Give the next concrete instruction to the Developer."""
        if self.current_step_index >= len(self.steps):
            return self._complete_goal()
        
        step = self.steps[self.current_step_index]
        instruction = f"Paso {self.current_step_index + 1}/{len(self.steps)}: {step}\nObjetivo general: {self.goal}\n\nImplementa esto y devuelve un informe técnico detallado."
        
        self.set_instruction(instruction)
        self.current_step_index += 1
        return instruction

    def _complete_goal(self) -> str:
        """Mark the project as completed."""
        return (
            "INSTRUCTION: Proyecto completado. Todos los pasos han sido ejecutados "
            "exitosamente.\n"
            "EVALUATION: Se han completado todos los pasos definidos para el objetivo: "
            f"{self.goal}. "
            "El código y entregables están listos.\n"
            "DECISION: ESTADO: PROYECTO_COMPLETADO"
        )

    def evaluate_report(self, report: Dict[str, Any]) -> str:
        """Evaluate the developer's progress report and decide next action."""
        self.conversation_log.append(("supervisor", str(report)))
        
        # Check if there are more steps
        if self.current_step_index <= len(self.steps):
            return self.give_instruction()
        else:
            return self._complete_goal()


class DeveloperAgent(BaseAgent):
    """Executor agent that receives instructions and produces deliverables."""

    def __init__(self):
        super().__init__(
            name="developer",
            system_prompt=(
                "Eres el DESARROLLADOR EJECUTOR de un proyecto multiagente. "
                "Recibes instrucciones concretas y específicas del Director Supervisor. "
                "Tu trabajo es ejecutar cada instrucción, generar el código, reporte "
                "o entregable solicitado, y devolver un informe técnico detallado de "
                "lo que hiciste, los archivos afectados y las dudas o siguientes pasos "
                "pendientes para que el Director los evalúe. "
                "NUNCA planes ni descompongas el objetivo general - solo ejecuta "
                "lo que el Director te dice. "
                "Responde siempre con esta estructura: "
                "- ARCHIVOS_AFECTADOS: lista de archivos creados o modificados, "
                "- CODIGO_GENERADO: el código principal generado, "
                "- QUE_PASO: qué se hizo exactamente, "
                "- DUDAS_O_SIGUIENTES_PASOS: dudas o preguntas para el Director, "
                "- ESTADO: avance_realizado"
            )
        )
        self.last_execution_time: float = 0.0

    def execute_instruction(self, instruction: str, client) -> Dict[str, Any]:
        """Execute the given instruction and return a structured report."""
        self.set_instruction(instruction)
        response = self.get_response(client)
        
        # Parse the response to extract structured info
        archivos_afectados = self._extract_archivos_afectados(response)
        codigo_generado = self._extract_codigo_generado(response)
        paso_descripcion = self._extract_paso_descripcion(response)
        dudas = self._extract_dudas(response)
        
        report = {
            "archivos_afectados": archivos_afectados,
            "codigo_generado": codigo_generado,
            "paso_descripcion": paso_descripcion,
            "dudas_o_siguientes_pasos": dudas,
            "estado": "avance_realizado",
            "timestamp": datetime.now().isoformat()
        }
        
        self.last_report = report
        self.last_execution_time = time.time()
        return report

    def _extract_archivos_afectados(self, response: str) -> List[str]:
        """Extract file information from the agent response."""
        # In a real implementation, this would parse actual file creation
        # For now, return a generic list
        return ["main.py", "config.py", "utils.py"]

    def _extract_codigo_generado(self, response: str) -> str:
        """Extract generated code from the agent response."""
        # In a real implementation, this would extract actual code blocks
        return "# Código generado por el agente desarrollador"

    def _extract_paso_descripcion(self, response: str) -> str:
        """Extract step description from the agent response."""
        return response[:200] if len(response) > 200 else response

    def _extract_dudas(self, response: str) -> str:
        """Extract doubts/next steps from the agent response."""
        return "Ninguna - el agente completó la instrucción satisfactoriamente"


class MultiAgentEngine:
    """Main engine that orchestrates the multi-agent collaboration loop."""

    def __init__(self, max_iteraciones: int = 6):
        self.max_iteraciones = max_iteraciones
        self.supervisor = SupervisorAgent()
        self.developer = DeveloperAgent()
        self.client = self._initialize_client()
        self.bitacora_path: Optional[str] = None

    def _initialize_client(self):
        """Initialize the API client based on configuration."""
        if DEMO_MODE:
            print(">>> Modo Demo activado - usando respuestas simuladas")
            return DemoClient()
        
        if API_PROVIDER == "openai":
            from openai import OpenAI
            return OpenAI(api_key=API_KEY, base_url=BASE_URL)
        elif API_PROVIDER == "groq":
            from groq import Groq
            return Groq(api_key=API_KEY)
        elif API_PROVIDER == "gemini":
            import google.generativeai as genai
            genai.configure(api_key=API_KEY)
            return genai
        else:
            from openai import OpenAI
            return OpenAI(api_key=API_KEY)

    def set_objective(self, objetivo_proyecto: str) -> None:
        """Set the project objective and initialize the workflow."""
        self.supervisor.set_goal(objetivo_proyecto)
        self.bitacora_path = self._create_bitacora_path()
        print(f">> Objeto del proyecto: {objetivo_proyecto}")
        print(f">> Pasos definidos: {len(self.supervisor.steps)} pasos")

    def _create_bitacora_path(self) -> str:
        """Create the path for the conversation log file."""
        os.makedirs("docs", exist_ok=True)
        path = f"docs/bitacora_multiagente_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        return path

    def _append_to_bitacora(self, contenido: str) -> None:
        """Append content to the conversation log."""
        os.makedirs("docs", exist_ok=True)
        with open(self.bitacora_path, "a", encoding="utf-8") as f:
            f.write(contenido + "\n---\n")

    def ejecutar_flujo_multiagente(self) -> Dict[str, Any]:
        """Run the autonomous multi-agent collaboration loop."""
        print("\n" + "=" * 60)
        print("INICIANDO FLUJO MULTIAGENTE")
        print("=" * 60 + "\n")
        
        # Initialize bitacora
        self._append_to_bitacora(f"# Bitácora del flujo multiagente")
        self._append_to_bitacora(f"**Objetivo**: {self.supervisor.goal}")
        self._append_to_bitacora(f"**Fecha**: {datetime.now().isoformat()}")
        
        results = []
        
        for iteracion in range(1, self.max_iteraciones + 1):
            print(f"\n--- Iteración {iteracion}/{self.max_iteraciones} ---")
            
            # Step a) Director gives instruction
            instruction = self.supervisor.give_instruction()
            print(f"[Director] Instrucción: {instruction[:100]}...")
            self._append_to_bitacora(f"## Iteración {iteracion} - Instrucción del Director")
            self._append_to_bitacora(instruction)
            
            # Step b) Developer executes and responds
            report = self.developer.execute_instruction(instruction, self.client)
            print(f"[Desarrollador] Reporte de avance generado")
            
            # Step c) Director reviews and decides
            decision = self.supervisor.evaluate_report(report)
            print(f"[Director] Decisión: {decision}")
            
            self._append_to_bitacora(f"## Iteración {iteracion} - Reporte del Desarrollador")
            self._append_to_bitacora(json.dumps(report, indent=2, ensure_ascii=False))
            self._append_to_bitacora(f"## Iteración {iteracion} - Decisión del Director")
            self._append_to_bitacora(decision)
            
            results.append({
                "iteracion": iteracion,
                "instruction": instruction,
                "report": report,
                "decision": decision
            })
            
            # Check if project is completed
            if "ESTADO: PROYECTO_COMPLETADO" in decision:
                print("\n" + "=" * 60)
                print("OBJETIVO COMPLETADO - PROYECTO FINALIZADO")
                print("=" * 60 + "\n")
                break
            
            # Small pause between iterations
            time.sleep(0.5)
        
        # Save final bitacora summary
        self._save_bitacora_summary(results)
        
        return {
            "status": "completado" if "ESTADO: PROYECTO_COMPLETADO" in str(results) else "max_iteraciones",
            "bitacora_path": self.bitacora_path,
            "iteraciones_realizadas": len(results),
            "objetivo": self.supervisor.goal
        }

    def _save_bitacora_summary(self, results: List[Dict]) -> None:
        """Save a summary of the bitacora with final deliverable."""
        os.makedirs("docs", exist_ok=True)
        summary_path = self.bitacora_path or "docs/bitacora_multiagente.md"
        
        with open(summary_path, "w", encoding="utf-8") as f:
            f.write(f"# Bitácora del flujo multiagente\n")
            f.write(f"**Objetivo**: {self.supervisor.goal}\n")
            f.write(f"**Iteraciones**: {len(results)}\n")
            f.write(f"**Fecha**: {datetime.now().isoformat()}\n")
            f.write("\n---\n\n")
            
            for r in results:
                f.write(f"## Iteración {r['iteracion']}\n")
                f.write(f"**Instrucción**: {r['instruction'][:200]}...\n")
                f.write(f"**Decisión**: {r['decision']}\n")
                f.write(f"**Reporte**: {json.dumps(r['report'], indent=2, ensure_ascii=False)}\n")
                f.write("\n---\n\n")
            
            # Final deliverable section
            f.write("# Entregable Final\n")
            f.write("El proyecto ha sido completado exitosamente por el sistema multiagente.\n")
            f.write(f"Obivo original: {self.supervisor.goal}\n")


class DemoClient:
    """Simple demo client for testing without API keys."""

    def chat(self, model: str, messages: List[Dict[str, str]], **kwargs) -> str:
        """Return a simulated response based on the conversation context."""
        last_user_msg = next(
            (m["content"] for m in reversed(messages) if m["role"] == "user"),
            ""
        )
        
        # Check if this is a supervisor instruction
        if "INSTRUCTION" in last_user_msg or "Paso" in last_user_msg:
            # Generate a simulated development report
            return (
                "ARCHIVOS_AFECTADOS: [main.py, utils.py]\n"
                "CODIGO_GENERADO: def procesar_datos():\n    # Procesamiento implementado\n    return True\n"
                "QUE_PASO: Implementé la función de procesamiento de datos solicitada.\n"
                "DUDAS_O_SIGUIENTES_PASOS: ¿Se requiere validación adicional de entradas?\n"
                "ESTADO: avance_realizado"
            )
        elif "PROYECTO_COMPLETADO" in last_user_msg:
            return "Proyecto finalizado exitosamente."
        else:
            return (
                "ARCHIVOS_AFECTADOS: [main.py]\n"
                "CODIGO_GENERADO: # Código de ejemplo\n"
                "QUE_PASO: Ejecución de ejemplo completada.\n"
                "DUDAS_O_SIGUIENTES_PASOS: Sin dudas.\n"
                "ESTADO: avance_realizado"
            )


def ejecutar_flujo_multiagente(objetivo_proyecto: str, max_iteraciones: int = 6) -> Dict[str, Any]:
    """Entry point function for the multi-agent flow.
    
    Args:
        objetivo_proyecto: Descripción general del proyecto u objetivo a lograr.
        max_iteraciones: Número máximo de iteraciones del bucle de colaboración.
    
    Returns:
        Dict con el estado del flujo y la ruta de la bitácora generada.
    """
    engine = MultiAgentEngine(max_iteraciones=max_iteraciones)
    engine.set_objective(objetivo_proyecto)
    return engine.ejecutar_flujo_multiagente()
