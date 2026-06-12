from fastapi import FastAPI, UploadFile, File, Depends, HTTPException, Form
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import os
import sys

# Importar modelos y funciones
sys.path.append(os.path.dirname(__file__))

from database import get_db, engine, Base
from routes.articulos import router as articulos_router
from routes.requerimientos import router as requerimientos_router
from routes.proveedores import router as proveedores_router
from routes.reportes import router as reportes_router

# Crear instancia de FastAPI
app = FastAPI(
    title="Sistema de Solicitud de Adquisiciones",
    description="Sistema para gestionar precios y solicitudes de compra",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Montar archivos estáticos
try:
    app.mount("/static", StaticFiles(directory="../frontend"), name="static")
except Exception as e:
    print(f"Nota: No se pudieron montar archivos estáticos: {e}")

# Incluir routers
app.include_router(articulos_router, prefix="/api/articulos", tags=["Artículos"])
app.include_router(requerimientos_router, prefix="/api/requerimientos", tags=["Requerimientos"])
app.include_router(proveedores_router, prefix="/api/proveedores", tags=["Proveedores"])
app.include_router(reportes_router, prefix="/api/reportes", tags=["Reportes"])

@app.get("/")
async def root():
    return {"mensaje": "Sistema de Solicitud de Adquisiciones - API"}

@app.get("/health")
async def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=False)
