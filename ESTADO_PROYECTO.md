# 📄 ESTADO ACTUAL DEL PROYECTO IA_PORTAFOLIO

**Fecha:** 28 de noviembre de 2026  
**Usuario:** Jeison Alexis Sánchez Ante  
**Objetivo:** Portafolio web profesional en Django reutilizando la app `automations`

---

## 1. Resumen y objetivo del proyecto

Este proyecto es un **portafolio web personal** construido con **Django 6.1.1** donde se muestra la información profesional de Jeison Alexis Sánchez Ante, estudiante de Ingeniería en Informática en INACAP. La app principal es `automations`, que contiene todos los modelos, vistas y templates necesarios para renderizar el portafolio en una sola página con navegación anclada.

El objetivo es tener un sitio moderno y fluido con:
- Landing page con secciones ancladas (#inicio, #sobre-mi, #habilidades, #proyectos, #formación, #contacto)
- Panel de administración (`/admin`) para gestionar contenido sin tocar código
- Diseño oscuro profesional con tema personalizado
- Formulario de contacto con validación y mensajes de Django
- Gestión de habilidades, educación, proyectos y perfil personal

---

## 2. Estructura actual de carpetas y archivos clave

### Estructura del proyecto (`E:\proyecto\ia_portafolio\`)
```
ia_portafolio/          # Configuración Django project
├─ automations/         # App principal
│   ├─ models.py        # Modelos: Profile, SkillCategory, Skill, Project, Education, ContactMessage
│   ├─ views.py         # Vista landing_page con formulario y perfil
│   ├─ admin.py         # Registros de admin para todos los modelos
│   ├─ urls.py          # URLs del app (landing_page)
│   ├─ management/      # Comandos personalizados (initial_data)
│   └─ migrations/      # 0001_initial.py (migraciones aplicadas)
│
├─ static/automations/  # Archivos estáticos
│   ├─ css/             │   ├─ landing_page.css (base previa)
│   │   └─ portfolio.css (Tema oscuro profesional NUEVO)
│   └─ js/              │   └─ portfolio.js (IntersectionObserver, menú móvil, validación)
│
├─ templates/automations/ │ └─ landing_page.html (HTML principal con navegación y formulario)
│
├─ db.sqlite3           # Base de datos SQLite con datos cargados
├─ manage.py            # Línea de comandos Django
├─ README.md            # Documentación general del proyecto
├─ PROYECTO_ACTUAL.txt  # Estado detallado anterior
├─ quick_start.bat    # Comandos rápidos de referencia
└─ ESTADO_PROYECTO.md  # ← Este documento (estado de continuidad)
```

### Archivos clave creados o modificados durante esta sesión:
- `static/automations/css/portfolio.css` - Tema oscuro profesional con colores #070b14, #131b2e, #00a8ff/#3b82f6
- `static/automations/js/portfolio.js` - Interacción con IntersectionObserver, menú hamburguesa, validación de formulario
- `automations/models.py` - Modelos completos (agregado `ProjectManager.publicados()`)
- `automations/views.py` - Vista landing_page corregida (uso de `usuario__username` en lugar de `user__isnull`)
- `automations/management/commands/initial_data.py` - Comando para crear categorías y proyectos de ejemplo
- `templates/automations/landing_page.html` - HTML con Google Fonts, CSS/JS incluidos, mensajes Django
- `README.md` - Actualizado con instrucciones de ejecución y acceso admin
- `PROYECTO_ACTUAL.txt` - Registro detallado del estado
- `quick_start.bat` - Comandos rápidos de acceso
- `run_*.bat` - Varios lotes para migraciones, datos, check, etc.

---

## 3. Qué ya está completado y probado

### ✅ Migraciones y base de datos
- `python manage.py makemigrations automations` → creado `0001_initial.py`
- `python manage.py migrate` → aplicadas(contenttypes, auth, automations, contenttypes, sessions)
- `python manage.py check` → **"System check identified no issues (0 silenced)"**

### ✅ Datos iniciales
- Comando `python manage.py initial_data` ejecutado exitosamente
- 5 categorías de habilidades creadas: "Lenguajes de programación", "Desarrollo web", "Bases de datos", "Herramientas y tecnologías", "Otras competencias"
- 14 habilidades asociadas con niveles (Avanzado, Intermedio, Principiante)
- 2 proyectos provisionales con `is_placeholder=True` y etiqueta **[Proyecto de ejemplo - Reemplacer]**
- Educación INACAP + 3 certificaciones oficiales agregadas

### ✅ Diseño visual (Dark Theme)
- `static/automations/css/portfolio.css` - Tema oscuro profesional
  - Fondo: #070b14 (negro azulado)
  - Tarjetas: #131b2e (gris oscuro)
  - Acentos: #00a8ff / #3b82f6 (azul eléctrico)
  - Tipografía: Inter y JetBrains Mono desde Google Fonts
  - Responsive: móvil, tablet y escritorio
  - Menú hamburguesa en móvil, scroll suave, hover animations
  - IntersectionObserver para animaciones al hacer scroll

- `static/automations/js/portfolio.js` - Interactividad
  - Activación de enlaces ancla suaves
  - Efecto de header al hacer scroll
  - Validación de formulario de contacto
  - Menú hamburguesa móvil con animación de barras
  - Efectos hover en tarjetas y botones

### ✅ Formulario de contacto
- Validación en campos: nombre, correo, asunto, mensaje
- Mensajes de confirmación con `django.contrib.messages`
- Envío guardado en base de datos `ContactMessage`
- Intento de envío de correo (modo consola por defecto)

### ✅ Panel de administración
- Todos los modelos registrados en admin:
  - **Profile**: nombre completo, título/especialidad, frase de presentación, descripción, intereses tecnológicos, objetivos profesionales, foto de perfil (ImageField), archivo CV (FileField), correo, GitHub, LinkedIn, enlace extra opcional
  - **SkillCategory y Skill**: categorías ordenables y habilidades con nivel y orden
  - **Project**: título, descripción, imagen, tecnologías (método `tecnologias_lista()`), fecha, GitHub, demo opcional, `is_placeholder`, orden
  - **Education**: institución, carrera, fecha inicio, fecha fin, descripción, orden
  - **ContactMessage**: nombre, correo, asunto, mensaje, fecha de creación, estado leído

### ✅ Landing page
- Secciones ancladas: #inicio, #sobre-mi, #habilidades, #proyectos, #formación, #contacto
- Navegación fija con enlaces suaves al hacer clic
- Formulario de contacto integrado
- Mostrar avisos discretos si no hay datos en Profile ("Configurar desde /admin")
- Mostrar proyectos con `is_placeholder=True` etiquetados como `[Proyecto de ejemplo - Reemplacer]`

---

## 4. Estado de los datos actuales (Base de datos)

### 👤 Perfil (Profile)
- **Nombre:** JEISON ALEXIS SANCHEZ ANTE
- **GitHub:** github.com/aleckSTAR
- **Correo:** (campo vacío en la BD - pendiente de completar desde /admin)
- **Título:** Estudiante de Ingeniería en Informática / Software (2.º Año) • Soporte Técnico TI & Mantenimiento de Hardware
- **Frase de presentación:** Estudiante de segundo año de Ingeniería en Informática / Software en INACAP, con sólidos conocimientos prácticos en soporte técnico computacional, formateo y restauración de equipos, instalación de sistemas operativos multiplataforma (Windows, Linux y macOS) y diagnóstico de fallas de hardware y software. Experiencia en ensamblaje de PC, mantenimiento térmico preventivo, bases de datos MySQL y desarrollo web asistido por IA. Orientado a la resolución ágil de incidencias, atención cordial a usuarios y trabajo responsable en Mesa de Ayuda (Help Desk) o soporte en terreno.
- **Intereses tecnológicos:** Sistemas operativos (Windows, Linux, macOS), hardware y mantenimiento, soporte técnico TI, bases de datos MySQL, desarrollo web (Python, Django, HTML/CSS/JS), IA aplicada al desarrollo
- **Objetivos profesionales:** Convertirse en desarrollador full stack profesional especializado en soluciones tecnológicas integradas, liderar equipos de soporte TI o desarrollar aplicaciones innovadoras que impacten positivamente

### 🎓 Educación (Education)
1. **inacap** - analista programador (2025-02-06)
2. **IP INACAP, Sede Santiago Sur** - Ingeniería en Informática / Software (2025-03-01) - *en curso, 2.º Año*
3. **IP INACAP** - Certificaciones Oficiales (2025-01-01)
   - Certificado en Infraestructura TI Segura (144 hrs)
   - Certificado en Desarrollador Full Stack (144 hrs)
   - Certificado en Desarrollo de Aplicaciones Iniciales (162 hrs)

### 🛠️ Habilidades (Skill + SkillCategory)
**5 Categorías:**
1. **Lenguajes de programación**
   - Python (Avanzado)
   - JavaScript (Avanzado)
   - TypeScript (Intermedio)
2. **Desarrollo web**
   - Django (Avanzado)
   - React (Intermedio)
   - HTML5/CSS3 (Avanzado)
3. **Bases de datos**
   - PostgreSQL (Avanzado)
   - SQLite (Avanzado)
   - MySQL (Intermedio)
4. **Herramientas y tecnologías**
   - Docker (Intermedio)
   - Git (Avanzado)
   - CI/CD (Principiante)
5. **Otras competencias**
   - Arquitectura de Software (Intermedio)
   - Testing (Intermedio)
   - API REST (Avanzado)

### 📁 Proyectos provisionales (Project)
1. **Portafolio Personal** | `is_placeholder=True` | Tecnologias: Python, Django, HTML5, CSS3, JavaScript
2. **API de Tareas** | `is_placeholder=True` | Tecnologias: Python, Django REST Framework, SQLite
   - Ambos etiquetados con: **[Proyecto de ejemplo - Reemplacer]**

### 📧 ContactMessage (vacío)
- No hay mensajes de contacto en la base de datos aún

---

## 5. Tareas pendientes para la próxima sesión

### 🔹 Crear superusuario y cargar datos reales desde /admin
- Ejecutar: `.\.venv\Scripts\python manage.py createsuperuser`
- Ingresar a `http://127.0.0.1:8000/admin`
- Completar el perfil de Jeison:
  - Correo electrónico
  - Perfil de LinkedIn (aunque no estaba en el CV original)
  - Foto de perfil (ImageField)
  - Archivo CV (FileField)
- Agregar educación y experiencia laboral detallada
- Verificar y completar los campos del modelo Profile que quedaron vacíos

### 🔹 Reemplazar proyectos de ejemplo por proyectos reales
- Entrar a la sección "Proyectos" en admin
- Para cada proyecto real:
  - Cambiar `is_placeholder` de `True` a `False`
  - Agregar el título real
  - Agregar descripción, tecnologías, fecha
  - Agregar enlace GitHub real
  - Agregar enlace demo desplegado si existe
  - Quitar la etiqueta `[Proyecto de ejemplo - Reemplacer]`
- Agregar nuevos proyectos correspondientes a las "páginas que tengo para subir"

### 🔹 Configurar .gitignore y subir repositorio a GitHub
- Crear archivo `.gitignore` para Django/SQLite
- Ignorar `db.sqlite3`, `media/`, `staticfiles/`, `*.pyc`, `__pycache__/`
- Subir repositorio a GitHub (nombre: `portafolio`)
- Agregar README con instrucciones de uso

### 🔹 Preparar despliegue en producción
- Cambiar `DEBUG = False` en `settings.py`
- Configurar `ALLOWED_HOSTS` (['.onrender.com', '.pythonanywhere.com'] o similar)
- Ejecutar `python manage.py collectstatic` para recolectar archivos estáticos
- Configurar el servidor (PythonAnywhere o Render)
- Revisar configuración de emails en producción
- Revisar seguridad (CSRF, HTTPS, etc.)

### 🔹 Páginas adicionales por subir
- El usuario mencionó "las pag que tengo para subir"
- Estos serían proyectos adicionales en la sección Proyectos
- Deben agregarse con `is_placeholder=False`
- Incluir enlaces GitHub y demos desplegadas

---

## 6. Comandos rápidos de referencia

### 🔹 Levantar servidor local
```bash
cd E:\proyecto\ia_portafolio
.\.venv\Scripts\python manage.py runserver
# Luego visitar: http://127.0.0.1:8000
```

### 🔹 Acceder al panel administrativo
```bash
# Primera vez: crear superusuario
.\.venv\Scripts\python manage.py createsuperuser

# Luego ingresar:
http://127.0.0.1:8000/admin
# Usuario: (nombre de usuario creado)
# Contraseña: (contraseña definida al crear)
```

### 🔹 Comandos de migración y datos
```bash
# Si realizas cambios en modelos:
.\.venv\Scripts\python manage.py makemigrations automations
.\.venv\Scripts\python manage.py migrate

# Verificar que no hay errores:
.\.venv\Scripts\python manage.py check

# Cargar datos iniciales (solo primera vez):
.\.venv\Scripts\python manage.py initial_data
```

### 🔹 Para continuar el proyecto
```bash
# Ver estado actual (archivo creado en esta sesión):
type PROYECTO_ACTUAL.txt

# Ver comandos rápidos:
type quick_start.bat
```

### 🔹 Archivos útiles para reanudar
- `ESTADO_PROYECTO.md` - Este documento (estado de continuidad)
- `PROYECTO_ACTUAL.txt` - Registro detallado anterior
- `quick_start.bat` - Comandos de acceso rápido
- `db.sqlite3` - Base de datos con datos actuales
- `media/` - Directorio para archivos subidos (fotos, CVs)
- `static/automations/css/portfolio.css` - Tema oscuro
- `static/automations/js/portfolio.js` - Interactividad

---

## 📌 Próximos pasos

1. **Reanudar cuándo:** Cuando esté listo para publicar las páginas adicionales
2. **Primera acción:** `cd E:\proyecto\ia_portafolio && .venv\Scripts\python manage.py runserver`
3. **Ingresar admin:** `http://127.0.0.1:8000/admin`
4. **Completar datos:** Perfil, educación, proyectos reales
5. **Subir repositorio:** Configurar Git y subir a GitHub

---

**Documento generado:** 28 de noviembre de 2026  
**Próxima acción:** Usuario reanuda para publicar páginas y completar datos desde /admin