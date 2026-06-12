from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from sqlalchemy import delete
from pydantic import BaseModel
import openpyxl
from io import BytesIO
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from database import get_db
from database import Articulo

router = APIRouter()

# ===== ESQUEMAS PYDANTIC =====

class ArticuloCreate(BaseModel):
    codigo_sum: str
    codigo: str
    rubro: str
    clase: str
    item: str
    descripcion: str
    especificaciones_tecnicas: str
    presentacion: str

class ArticuloUpdate(BaseModel):
    codigo_sum: str = None
    codigo: str = None
    rubro: str = None
    clase: str = None
    item: str = None
    descripcion: str = None
    especificaciones_tecnicas: str = None
    presentacion: str = None

# ===== CRUD ARTÍCULOS =====

@router.get("/")
async def listar_articulos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Listar todos los artículos"""
    articulos = db.query(Articulo).offset(skip).limit(limit).all()
    return articulos

@router.get("/{articulo_id}")
async def obtener_articulo(articulo_id: int, db: Session = Depends(get_db)):
    """Obtener un artículo específico"""
    articulo = db.query(Articulo).filter(Articulo.id == articulo_id).first()
    if not articulo:
        raise HTTPException(status_code=404, detail="Artículo no encontrado")
    return articulo

@router.post("/")
async def crear_articulo(
    articulo: ArticuloCreate,
    db: Session = Depends(get_db)
):
    """Crear un nuevo artículo"""
    articulo_existente = db.query(Articulo).filter(Articulo.codigo_sum == articulo.codigo_sum).first()
    if articulo_existente:
        raise HTTPException(status_code=400, detail="Artículo con este código ya existe")
    
    nuevo_articulo = Articulo(
        codigo_sum=articulo.codigo_sum,
        codigo=articulo.codigo,
        rubro=articulo.rubro,
        clase=articulo.clase,
        item=articulo.item,
        descripcion=articulo.descripcion,
        especificaciones_tecnicas=articulo.especificaciones_tecnicas,
        presentacion=articulo.presentacion
    )
    db.add(nuevo_articulo)
    db.commit()
    db.refresh(nuevo_articulo)
    return nuevo_articulo

@router.put("/{articulo_id}")
async def actualizar_articulo(
    articulo_id: int,
    articulo: ArticuloUpdate,
    db: Session = Depends(get_db)
):
    """Actualizar un artículo"""
    articulo_db = db.query(Articulo).filter(Articulo.id == articulo_id).first()
    if not articulo_db:
        raise HTTPException(status_code=404, detail="Artículo no encontrado")
    
    if articulo.codigo_sum:
        articulo_db.codigo_sum = articulo.codigo_sum
    if articulo.codigo:
        articulo_db.codigo = articulo.codigo
    if articulo.rubro:
        articulo_db.rubro = articulo.rubro
    if articulo.clase:
        articulo_db.clase = articulo.clase
    if articulo.item:
        articulo_db.item = articulo.item
    if articulo.descripcion:
        articulo_db.descripcion = articulo.descripcion
    if articulo.especificaciones_tecnicas:
        articulo_db.especificaciones_tecnicas = articulo.especificaciones_tecnicas
    if articulo.presentacion:
        articulo_db.presentacion = articulo.presentacion
    
    db.commit()
    db.refresh(articulo_db)
    return articulo_db

@router.delete("/{articulo_id}")
async def eliminar_articulo(articulo_id: int, db: Session = Depends(get_db)):
    """Eliminar un artículo"""
    articulo = db.query(Articulo).filter(Articulo.id == articulo_id).first()
    if not articulo:
        raise HTTPException(status_code=404, detail="Artículo no encontrado")
    
    db.delete(articulo)
    db.commit()
    return {"mensaje": "Artículo eliminado correctamente"}

# ===== IMPORTAR DESDE EXCEL =====

@router.post("/importar-excel/")
async def importar_excel(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """Importar artículos desde Excel"""
    try:
        contenido = await file.read()
        wb = openpyxl.load_workbook(BytesIO(contenido))
        ws = wb.active
        
        articulos_creados = 0
        errores = []
        
        # Saltar encabezado (fila 1)
        for idx, row in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
            try:
                if not row[0]:  # Si la primera columna está vacía, saltar
                    continue
                
                codigo_sum = str(row[0]).strip()
                codigo = str(row[1]).strip() if row[1] else ""
                rubro = str(row[2]).strip() if row[2] else ""
                clase = str(row[3]).strip() if row[3] else ""
                item = str(row[4]).strip() if row[4] else ""
                descripcion = str(row[5]).strip() if row[5] else ""
                especificaciones = str(row[6]).strip() if row[6] else ""
                presentacion = str(row[7]).strip() if row[7] else ""
                
                # Verificar si ya existe
                existente = db.query(Articulo).filter(Articulo.codigo_sum == codigo_sum).first()
                if existente:
                    errores.append(f"Fila {idx}: Código {codigo_sum} ya existe")
                    continue
                
                nuevo_articulo = Articulo(
                    codigo_sum=codigo_sum,
                    codigo=codigo,
                    rubro=rubro,
                    clase=clase,
                    item=item,
                    descripcion=descripcion,
                    especificaciones_tecnicas=especificaciones,
                    presentacion=presentacion
                )
                db.add(nuevo_articulo)
                articulos_creados += 1
            
            except Exception as e:
                errores.append(f"Fila {idx}: {str(e)}")
        
        db.commit()
        return {
            "mensaje": f"{articulos_creados} artículos importados correctamente",
            "articulos_creados": articulos_creados,
            "errores": errores
        }
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error al procesar Excel: {str(e)}")
