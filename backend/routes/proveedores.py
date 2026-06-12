from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from database import get_db, Proveedor, PrecioProveedor, Articulo, Requerimiento

router = APIRouter()

# ===== ESQUEMAS PYDANTIC =====

class CrearProveedor(BaseModel):
    requerimiento_id: int
    nombre: str
    cuit: str

class AgregarPrecio(BaseModel):
    articulo_id: int
    precio_unitario: float

# ===== CRUD PROVEEDORES =====

@router.get("/requerimiento/{requerimiento_id}")
async def listar_proveedores_por_requerimiento(requerimiento_id: int, db: Session = Depends(get_db)):
    """Listar proveedores de un requerimiento"""
    requerimiento = db.query(Requerimiento).filter(Requerimiento.id == requerimiento_id).first()
    if not requerimiento:
        raise HTTPException(status_code=404, detail="Requerimiento no encontrado")
    
    proveedores = db.query(Proveedor).filter(Proveedor.requerimiento_id == requerimiento_id).all()
    return proveedores

@router.get("/{proveedor_id}")
async def obtener_proveedor(proveedor_id: int, db: Session = Depends(get_db)):
    """Obtener un proveedor con sus precios"""
    proveedor = db.query(Proveedor).filter(Proveedor.id == proveedor_id).first()
    if not proveedor:
        raise HTTPException(status_code=404, detail="Proveedor no encontrado")
    
    precios = db.query(PrecioProveedor).filter(PrecioProveedor.proveedor_id == proveedor_id).all()
    
    precios_con_articulos = []
    for precio in precios:
        articulo = db.query(Articulo).filter(Articulo.id == precio.articulo_id).first()
        precios_con_articulos.append({
            "id": precio.id,
            "articulo": articulo,
            "precio_unitario": precio.precio_unitario
        })
    
    return {
        "id": proveedor.id,
        "nombre": proveedor.nombre,
        "cuit": proveedor.cuit,
        "requerimiento_id": proveedor.requerimiento_id,
        "creado_en": proveedor.creado_en,
        "precios": precios_con_articulos
    }

@router.post("/")
async def crear_proveedor(data: CrearProveedor, db: Session = Depends(get_db)):
    """Crear un nuevo proveedor"""
    requerimiento = db.query(Requerimiento).filter(Requerimiento.id == data.requerimiento_id).first()
    if not requerimiento:
        raise HTTPException(status_code=404, detail="Requerimiento no encontrado")
    
    nuevo_proveedor = Proveedor(
        requerimiento_id=data.requerimiento_id,
        nombre=data.nombre,
        cuit=data.cuit
    )
    db.add(nuevo_proveedor)
    db.commit()
    db.refresh(nuevo_proveedor)
    return {"mensaje": "Proveedor creado", "id": nuevo_proveedor.id}

@router.delete("/{proveedor_id}")
async def eliminar_proveedor(proveedor_id: int, db: Session = Depends(get_db)):
    """Eliminar un proveedor"""
    proveedor = db.query(Proveedor).filter(Proveedor.id == proveedor_id).first()
    if not proveedor:
        raise HTTPException(status_code=404, detail="Proveedor no encontrado")
    
    db.delete(proveedor)
    db.commit()
    return {"mensaje": "Proveedor eliminado"}

# ===== PRECIOS =====

@router.post("/{proveedor_id}/agregar-precio")
async def agregar_precio(
    proveedor_id: int,
    data: AgregarPrecio,
    db: Session = Depends(get_db)
):
    """Agregar precio de artículo para un proveedor"""
    proveedor = db.query(Proveedor).filter(Proveedor.id == proveedor_id).first()
    if not proveedor:
        raise HTTPException(status_code=404, detail="Proveedor no encontrado")
    
    articulo = db.query(Articulo).filter(Articulo.id == data.articulo_id).first()
    if not articulo:
        raise HTTPException(status_code=404, detail="Artículo no encontrado")
    
    # Verificar si ya existe
    existente = db.query(PrecioProveedor).filter(
        PrecioProveedor.proveedor_id == proveedor_id,
        PrecioProveedor.articulo_id == data.articulo_id
    ).first()
    
    if existente:
        existente.precio_unitario = data.precio_unitario
    else:
        nuevo_precio = PrecioProveedor(
            proveedor_id=proveedor_id,
            articulo_id=data.articulo_id,
            precio_unitario=data.precio_unitario
        )
        db.add(nuevo_precio)
    
    db.commit()
    return {"mensaje": "Precio agregado"}

@router.delete("/{proveedor_id}/eliminar-precio/{articulo_id}")
async def eliminar_precio(
    proveedor_id: int,
    articulo_id: int,
    db: Session = Depends(get_db)
):
    """Eliminar precio de un artículo para un proveedor"""
    precio = db.query(PrecioProveedor).filter(
        PrecioProveedor.proveedor_id == proveedor_id,
        PrecioProveedor.articulo_id == articulo_id
    ).first()
    
    if not precio:
        raise HTTPException(status_code=404, detail="Precio no encontrado")
    
    db.delete(precio)
    db.commit()
    return {"mensaje": "Precio eliminado"}

@router.get("/{proveedor_id}/precios-completos")
async def obtener_precios_completos(proveedor_id: int, db: Session = Depends(get_db)):
    """Obtener todos los precios de un proveedor con detalles de artículos"""
    proveedor = db.query(Proveedor).filter(Proveedor.id == proveedor_id).first()
    if not proveedor:
        raise HTTPException(status_code=404, detail="Proveedor no encontrado")
    
    precios = db.query(PrecioProveedor).filter(PrecioProveedor.proveedor_id == proveedor_id).all()
    
    resultado = []
    for precio in precios:
        articulo = db.query(Articulo).filter(Articulo.id == precio.articulo_id).first()
        resultado.append({
            "precio_id": precio.id,
            "articulo_id": articulo.id,
            "codigo_sum": articulo.codigo_sum,
            "codigo": articulo.codigo,
            "descripcion": articulo.descripcion,
            "especificaciones_tecnicas": articulo.especificaciones_tecnicas,
            "presentacion": articulo.presentacion,
            "precio_unitario": precio.precio_unitario
        })
    
    return resultado
