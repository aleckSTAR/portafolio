import subprocess
import sys

# Verificar si Pillow está instalado
try:
    import Pillow
    print("Pillow ya está instalado, versión:", Pillow.__version__)
    sys.exit(0)
except ImportError:
    print("Pillow no está instalado, instalando...")
    
# Instalar Pillow usando el entorno virtual
venv_python = r".venv\Scripts\python.exe"
result = subprocess.run([venv_python, "-m", "pip", "install", "Pillow"], capture_output=True, text=True, cwd=r"E:\proyecto\ia_portafolio")
print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)
if result.returncode == 0:
    print("Pillow instalado correctamente")
else:
    print("Error al instalar Pillow")
    sys.exit(1)