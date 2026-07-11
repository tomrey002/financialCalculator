```markdown
# Guía de Uso del Proyecto y Entornos Virtuales en Python

Este documento es una referencia rápida para recordar cómo configurar, activar y ejecutar este proyecto utilizando un entorno virtual (`venv`) en Linux.

---

## 📋 Requisitos Previos

Asegúrate de tener instalado el soporte para entornos virtuales y `pip` en tu sistema Linux:

```bash
sudo apt update
sudo apt install python3-venv python3-pip


🚀 Pasos para Ejecutar el Proyecto1. Crear el Entorno Virtual (Solo la primera vez)Si aún no has creado la carpeta .venv, ejecútalo desde la raíz del proyecto: 

python3 -m venv .venv

Nota: Si venv se queda colgado al intentar instalar pip, puedes crearlo sin pip e instalarlo manualmente después:Bashpython3 -m venv --without-pip .venv

source .venv/bin/activate

python3 -m ensurepip --upgrade

2. Activar el Entorno VirtualAntes de instalar dependencias o ejecutar tu script, activa el entorno:Bashsource .venv/bin/activate
(Verás que la terminal ahora muestra (.venv) al principio de la línea).

3. Instalar DependenciasCon el entorno activado, instala las librerías necesarias:Instalar una librería específica:Bash

pip install nombre_de_la_libreria¿

Instalar todas las librerías del proyecto:Bash

pip install -r requirements.txt

4. Ejecutar el ProgramaCon el entorno activado, ejecuta tu script normalmente:Bashpython3 tu_script.py

5. Salir/Desactivar el EntornoCuando hayas terminado de trabajar, desactiva el entorno con:Bashdeactivate

⚡ Formas de Ejecución RápidaEjecutar directamente sin activar el entornoSi no deseas activar el entorno con source, puedes llamar directamente al Python que está dentro de la carpeta .venv:

./.venv/bin/python3 tu_script.py

🛠️ Comandos ÚtilesAcciónComandoGuardar dependenciaspip freeze > requirements.txtInstalar dependencias guardadaspip install -r requirements.txtEliminar el entorno virtualrm -rf .venv

