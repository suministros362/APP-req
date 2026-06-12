@echo off
REM Script para iniciar el Sistema de Solicitud de Adquisiciones

echo.
echo ================================================
echo Sistema de Solicitud de Adquisiciones
echo ================================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python no está instalado o no está en el PATH
    pause
    exit /b 1
)

REM Instalar dependencias si no existen
echo Verificando dependencias...
cd backend
pip install -q -r requirements.txt
cd ..

echo.
echo Iniciando servidores...
echo.
echo [1] Iniciando FastAPI Backend (puerto 8000)...
start cmd /k "cd backend && python -m uvicorn main:app --host 0.0.0.0 --port 8000"

echo [2] Iniciando HTTP Server Frontend (puerto 8080)...
start cmd /k "cd frontend && python -m http.server 8080"

echo.
echo ================================================
echo Servidores iniciados correctamente
echo ================================================
echo.
echo Accede a la aplicación en:
echo   http://localhost:8080
echo.
echo Presiona cualquier tecla para cerrar esta ventana...
echo.

pause >nul
