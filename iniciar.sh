#!/bin/bash

# Script para iniciar el Sistema de Solicitud de Adquisiciones

echo ""
echo "================================================"
echo "Sistema de Solicitud de Adquisiciones"
echo "================================================"
echo ""

# Verificar si Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 no está instalado"
    exit 1
fi

# Instalar dependencias
echo "Verificando dependencias..."
cd backend
pip install -q -r requirements.txt
cd ..

echo ""
echo "Iniciando servidores..."
echo ""
echo "[1] Iniciando FastAPI Backend (puerto 8000)..."
cd backend
python -m uvicorn main:app --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!
cd ..

echo "[2] Iniciando HTTP Server Frontend (puerto 8080)..."
cd frontend
python -m http.server 8080 &
FRONTEND_PID=$!
cd ..

echo ""
echo "================================================"
echo "Servidores iniciados correctamente"
echo "================================================"
echo ""
echo "Accede a la aplicación en:"
echo "   http://localhost:8080"
echo ""
echo "PIDs de procesos:"
echo "   Backend: $BACKEND_PID"
echo "   Frontend: $FRONTEND_PID"
echo ""
echo "Para detener los servidores, presiona Ctrl+C"
echo ""

# Esperar a que se presione Ctrl+C
wait
