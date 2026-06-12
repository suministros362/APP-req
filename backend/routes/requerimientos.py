from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from database import get_db, Requerimiento, DetalleRequerimiento, Articulo

router = APIRouter()

# ===== ESQUEMAS PYDANTIC =====

class ArticuloSeleccionado(BaseModel):
    articulo_id: int
    cantidad: float

class CrearRequerimiento(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    articulos: List[ArticuloSeleccionado]

class ActualizarRequerimiento(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None

# ===== CRUD REQUERIMIENTOS =====

@router.get("/")
async def listar_requerimientos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Listar todos los requerimientos"""
    requerimientos = db.query(Requerimiento).offset(skip).limit(limit).all()
    resultado = []
    for req in requerimientos:
        detalles = db.query(DetalleRequerimiento).filter(
            DetalleRequerimiento.requerimiento_id == req.id
        ).all()
        resultado.append({
            "id": req.id,
            "nombre": req.nombre,
            "descripcion": req.descripcion,
            "estado": req.estado,
            "creado_en": req.creado_en,
            "cantidad_articulos": len(detalles)
        })
    return resultado

@router.get("/{requerimiento_id}")
async def obtener_requerimiento(requerimiento_id: int, db: Session = Depends(get_db)):
    """Obtener un requerimiento con sus detalles"""
    requerimiento = db.query(Requerimiento).filter(Requerimiento.id == requerimiento_id).first()
    if not requerimiento:
        raise HTTPException(status_code=404, detail="Requerimiento no encontrado")
    
    detalles = db.query(DetalleRequerimiento).filter(
        DetalleRequerimiento.requerimiento_id == requerimiento_id
    ).all()
    
    detalles_con_articulos = []
    for detalle in detalles:
        articulo = db.query(Articulo).filter(Articulo.id == detalle.articulo_id).first()
        detalles_con_articulos.append({
            "id": detalle.id,
            "articulo": articulo,
            "cantidad": detalle.cantidad
        })
    
    return {
        "id": requerimiento.id,
        "nombre": requerimiento.nombre,
        "descripcion": requerimiento.descripcion,
        "estado": requerimiento.estado,
        "creado_en": requerimiento.creado_en,
        "detalles": detalles_con_articulos
    }

@router.post("/")
async def crear_requerimiento(data: CrearRequerimiento, db: Session = Depends(get_db)):
    """Crear un nuevo requerimiento con artículos"""
    nuevo_requerimiento = Requerimiento(
        nombre=data.nombre,
        descripcion=data.descripcion
    )
    db.add(nuevo_requerimiento)
    db.flush()
    
    for articulo_sel in data.articulos:
        articulo = db.query(Articulo).filter(Articulo.id == articulo_sel.articulo_id).first()
        if not articulo:
            raise HTTPException(status_code=404, detail=f"Artículo {articulo_sel.articulo_id} no encontrado")
        
        detalle = DetalleRequerimiento(
            requerimiento_id=nuevo_requerimiento.id,
            articulo_id=articulo_sel.articulo_id,
            cantidad=articulo_sel.cantidad
        )
        db.add(detalle)
    
    db.commit()
    db.refresh(nuevo_requerimiento)
    return {"mensaje": "Requerimiento creado", "id": nuevo_requerimiento.id}

@router.put("/{requerimiento_id}")
async def actualizar_requerimiento(
    requerimiento_id: int,
    data: ActualizarRequerimiento,
    db: Session = Depends(get_db)
):
    """Actualizar un requerimiento"""
    requerimiento = db.query(Requerimiento).filter(Requerimiento.id == requerimiento_id).first()
    if not requerimiento:
        raise HTTPException(status_code=404, detail="Requerimiento no encontrado")
    
    if data.nombre:
        requerimiento.nombre = data.nombre
    if data.descripcion is not None:
        requerimiento.descripcion = data.descripcion
    
    db.commit()
    db.refresh(requerimiento)
    return requerimiento

@router.delete("/{requerimiento_id}")
async def eliminar_requerimiento(requerimiento_id: int, db: Session = Depends(get_db)):
    """Eliminar un requerimiento"""
    requerimiento = db.query(Requerimiento).filter(Requerimiento.id == requerimiento_id).first()
    if not requerimiento:
        raise HTTPException(status_code=404, detail="Requerimiento no encontrado")
    
    db.delete(requerimiento)
    db.commit()
    return {"mensaje": "Requerimiento eliminado"}

@router.post("/{requerimiento_id}/agregar-articulo")
async def agregar_articulo_requerimiento(
    requerimiento_id: int,
    articulo_id: int,
    cantidad: float,
    db: Session = Depends(get_db)
):
    """Agregar un artículo a un requerimiento"""
    requerimiento = db.query(Requerimiento).filter(Requerimiento.id == requerimiento_id).first()
    if not requerimiento:
        raise HTTPException(status_code=404, detail="Requerimiento no encontrado")
    
    articulo = db.query(Articulo).filter(Articulo.id == articulo_id).first()
    if not articulo:
        raise HTTPException(status_code=404, detail="Artículo no encontrado")
    
    # Verificar si ya existe
    existente = db.query(DetalleRequerimiento).filter(
        DetalleRequerimiento.requerimiento_id == requerimiento_id,
        DetalleRequerimiento.articulo_id == articulo_id
    ).first()
    
    if existente:
        existente.cantidad = cantidad
    else:
        detalle = DetalleRequerimiento(
            requerimiento_id=requerimiento_id,
            articulo_id=articulo_id,
            cantidad=cantidad
        )
        db.add(detalle)
    
    db.commit()
    return {"mensaje": "Artículo agregado al requerimiento"}

@router.delete("/{requerimiento_id}/eliminar-articulo/{articulo_id}")
async def eliminar_articulo_requerimiento(
    requerimiento_id: int,
    articulo_id: int,
    db: Session = Depends(get_db)
):
    """Eliminar un artículo de un requerimiento"""
    detalle = db.query(DetalleRequerimiento).filter(
        DetalleRequerimiento.requerimiento_id == requerimiento_id,
        DetalleRequerimiento.articulo_id == articulo_id
    ).first()
    
    if not detalle:
        raise HTTPException(status_code=404, detail="Artículo no encontrado en requerimiento")
    
    db.delete(detalle)
    db.commit()
    return {"mensaje": "Artículo eliminado del requerimiento"}
