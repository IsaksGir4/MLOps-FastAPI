#!/bin/bash

# Actualizar sistema
sudo apt update -y
sudo apt install -y python3-venv git

# Clonar el repositorio (reemplaza con tu usuario de GitHub)
cd /home/ubuntu
git clone https://github.com/IsaksGir4/MLOps-FastAPI.git
cd MLOps-FastAPI

# Crear entorno virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependencias
pip install --upgrade pip
pip install -r requirements.txt

# Levantar FastAPI temporalmente
nohup uvicorn main:app --host 0.0.0.0 --port 8000 &

