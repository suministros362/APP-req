from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import os

# Configuración de la base de datos
DATABASE_URL = "sqlite:///./app.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# ===== MODELOS =====

class Articulo(Base):
    __tablename__ = "articulos"
    
    id = Column(Integer, primary_key=True, index=True)
    codigo_sum = Column(String, unique=True, nullable=False)
    codigo = Column(String, nullable=False)
    rubro = Column(String, nullable=False)
    clase = Column(String, nullable=False)
    item = Column(String, nullable=False)
    descripcion = Column(String, nullable=False)
    especificaciones_tecnicas = Column(Text, nullable=False)
    presentacion = Column(String, nullable=False)
    creado_en = Column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    detalles_requerimiento = relationship("DetalleRequerimiento", back_populates="articulo", cascade="all, delete-orphan")
    precios = relationship("PrecioProveedor", back_populates="articulo", cascade="all, delete-orphan")


class Requerimiento(Base):
    __tablename__ = "requerimientos"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    descripcion = Column(String, nullable=True)
    estado = Column(String, default="en_progreso")  # en_progreso, finalizado
    creado_en = Column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    detalles = relationship("DetalleRequerimiento", back_populates="requerimiento", cascade="all, delete-orphan")
    proveedores = relationship("Proveedor", back_populates="requerimiento", cascade="all, delete-orphan")


class DetalleRequerimiento(Base):
    __tablename__ = "detalles_requerimiento"
    
    id = Column(Integer, primary_key=True, index=True)
    requerimiento_id = Column(Integer, ForeignKey("requerimientos.id"), nullable=False)
    articulo_id = Column(Integer, ForeignKey("articulos.id"), nullable=False)
    cantidad = Column(Float, nullable=False)
    
    # Relaciones
    requerimiento = relationship("Requerimiento", back_populates="detalles")
    articulo = relationship("Articulo", back_populates="detalles_requerimiento")


class Proveedor(Base):
    __tablename__ = "proveedores"
    
    id = Column(Integer, primary_key=True, index=True)
    requerimiento_id = Column(Integer, ForeignKey("requerimientos.id"), nullable=False)
    nombre = Column(String, nullable=False)
    cuit = Column(String, nullable=False)
    creado_en = Column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    requerimiento = relationship("Requerimiento", back_populates="proveedores")
    precios = relationship("PrecioProveedor", back_populates="proveedor", cascade="all, delete-orphan")


class PrecioProveedor(Base):
    __tablename__ = "precios_proveedor"
    
    id = Column(Integer, primary_key=True, index=True)
    proveedor_id = Column(Integer, ForeignKey("proveedores.id"), nullable=False)
    articulo_id = Column(Integer, ForeignKey("articulos.id"), nullable=False)
    precio_unitario = Column(Float, nullable=False)
    
    # Relaciones
    proveedor = relationship("Proveedor", back_populates="precios")
    articulo = relationship("Articulo", back_populates="precios")


# Crear las tablas
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
