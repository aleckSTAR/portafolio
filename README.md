# Motor Multiagente IA - ia-portafolio

Sistema multiagente autónomo en Django donde dos agentes de IA trabajan juntos
para completar proyectos o tareas definidos por el usuario.

## Arquitectura

El sistema consta de dos agentes distintos con roles diferenciados:

### 1. Agente Director / Supervisor (`supervisor_agent`)
- **Responsabilidad**: Descomponer el objetivo general en pasos claros, dar instrucciones
  concretas al Desarrollador, evaluar los reportes de avance y decidir cuándo el proyecto
  está completo.
- **Prohibición**: Está PROHIBIDO que ejecute o escribe el resultado final por sí mismo;
  solo planifica, revisa calidad y dirige.
- **Restricción crítica**: NUNCA simule al Agente Desarrollador ni intente ejecutar
  tareas de codificación.

### 2. Agente Desarrollador / Ejecutor (`developer_agent`)
- **Responsabilidad**: Recibir instrucciones puntuales del Director, ejecutarlas,
  generar el código, reporte o entregable solicitado, y devolver un informe técnico
  detallado de lo que hizo, los archivos afectados y las dudas o siguientes pasos pendientes.
- **Prohibición**: NUNCA planifique ni descomponga el objetivo general; solo ejecute
  lo que el Director le indique.
- **Restricción crítica**: NUNCA simule al Agente Supervisor ni tome decisiones de
  planificación o dirección.

## Bucle de Colaboración Autónomo

1. **Director** da una instrucción clara y concreta al Desarrollador
2. **Desarrollador** ejecuta la instrucción y genera un informe técnico detallado
3. **Director** revisa el avance, corrige errores si los hay y entrega la siguiente
   instrucción
4. El ciclo se repite hasta que el proyecto quede completado

El sistema usa llamadas separadas a la API con sus propios system prompts e historiales
independientes para cada agente.

## Comando de Consola

Lanza el motor multiagente desde Django:

```bash
python manage.py run_agents "Aquí va el proyecto o tarea que quiero que hagan"
```

### Opciones:

| Opción | Descripción |
|--------|-------------|
| `objetivo` | Descripción del proyecto o tarea (requerido) |
| `--max-iteraciones` | Número máximo de iteraciones del bucle (default: 6) |
| `--demo` | Ejecutar en modo demo sin necesidad de API key |

### Ejemplos:

```bash
# Modo demo (sin API key)
python manage.py run_agents "Crear un sistema de gestión de tareas con Django"

# Con iteraciones personalizadas
python manage.py run_agents "Crear un API de cálculo de impuestos" --max-iteraciones 8

# Modo demo explícito
python manage.py run_agents "Crear un modelo de reporte" --demo
```

## Configuración de API

El sistema está configurado para usar variables de entorno en `.env`:

| Variable | Descripción | Valor por defecto |
|----------|-------------|-------------------|
| `AI_API_PROVIDER` | Proveedor: openai, groq, gemini | openai |
| `AI_API_KEY` | Clave de la API | demo-key (modo demo) |
| `AI_BASE_URL` | URL base de la API | https://api.openai.com/v1 |
| `AI_MODEL_NAME` | Nombre del modelo | gpt-4o-mini |
| `AI_DEMO_MODE` | Forzar modo demo | false |

### Archivos de configuración:

- `.env.example` - Plantilla con todas las variables y valores por defecto
- `.env` - Archivo personalizado (nunca versionado con claves reales)

Si `AI_API_KEY` no está configurada o es `demo-key`, el sistema cambia automáticamente
al modo demo usando respuestas simuladas.

## Flujo de Comunicación

```
[Director] --> INSTRUCCIÓN CONCRETA --> [Desarrollador]
     ^                                                          |
     |                                                          v
     |                                              REPORTE TÉCNICO
     |                                                          |
     +-------------------------- EVALUACIÓN -----------------+
```

El Director evalúa cada reporte y decide:
- Si hay más pasos por dar → Siguiente instrucción
- Si el proyecto está completo → `ESTADO: PROYECTO_COMPLETADO`

## Ejecución del portafolio

### Levantar el servidor de desarrollo

```bash
cd E:\proyecto\ia_portafolio
.\.venv\Scripts\python manage.py runserver
```

El servidor estará disponible en: http://127.0.0.1:8000

### Acceso al panel de administración

Visita http://127.0.0.1:8000/admin para gestionar el contenido del portafolio.

**Cuenta de administrador:** Crea un superusuario con:

```bash
.\.venv\Scripts\python manage.py createsuperuser
```

Los campos requeridos serán: username, email, password.

### Datos iniciales ya configurados

Al ejecutar `python manage.py initial_data` se han creado:

- **5 categorías de habilidades:** Lenguajes de programación, Desarrollo web, Bases de datos, Herramientas y tecnologías, Otras competencias
- **Habilidades asociadas** con niveles (Principiante, Intermedio, Avanzado, Experto)
- **2 proyectos provisionales** marcados como ejemplos (`[Proyecto de ejemplo - Reemplazar]`):
  - Portafolio Personal
  - API de Tareas

### Estructura de archivos estáticos y multimedia

- `static/automations/css/landing_page.css` - Estilos base
- `static/automations/css/portfolio.css` - Tema oscuro profesional (añadido)
- `static/automations/js/portfolio.js` - Interacción con IntersectionObserver, menú hamburguesa, validación de formulario (añadido)
- `media/` - Directorio para archivos subidos (fotos de perfil, CVs, imágenes de proyectos)

### Creación de perfil

Inicia sesión en /admin y completa el modelo **Profile** con:
- Nombre completo, título/especialidad, frase de presentación
- Descripción sobre mí, intereses tecnológicos, objetivos profesionales
- Foto de perfil (ImageField), archivo CV (FileField)
- Correo, GitHub, LinkedIn y enlace opcional

### Migraciones

Si realizas cambios en los modelos, ejecuta:

```bash
.\.venv\Scripts\python manage.py makemigrations automations
.\.venv\Scripts\python manage.py migrate
```