"""
Script para cargar datos de prueba en la base de datos
Ejecutar: python seed_data.py (desde el directorio backend)
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from database import SessionLocal, Articulo, Requerimiento, DetalleRequerimiento, Proveedor, PrecioProveedor

db = SessionLocal()

# Limpiar datos existentes
db.query(PrecioProveedor).delete()
db.query(Proveedor).delete()
db.query(DetalleRequerimiento).delete()
db.query(Requerimiento).delete()
db.query(Articulo).delete()
db.commit()

# Crear artículos de ejemplo
articulos = [
    Articulo(
        codigo_sum="199020",
        codigo="2.9.2-1428.6",
        rubro="LIBRERIA, PAP. Y UTILES OFICINA",
        clase="BANDAS ELASTICAS",
        item="BANDAS ELASTICAS",
        descripcion="Bandas elásticas de caucho color negro",
        especificaciones_tecnicas="BANDAS ELASTICAS CHICAS 5 CM. X 2 MM. PRESENTACION 100 GRS",
        presentacion="Pack x 100 gr."
    ),
    Articulo(
        codigo_sum="199021",
        codigo="2.9.2-1428.7",
        rubro="LIBRERIA, PAP. Y UTILES OFICINA",
        clase="CLIPS",
        item="CLIPS METALICOS",
        descripcion="Clips metálicos para papeles",
        especificaciones_tecnicas="CLIPS No. 1 CAJA X 50 UNIDADES",
        presentacion="Caja x 50 unidades"
    ),
    Articulo(
        codigo_sum="199022",
        codigo="2.9.2-1428.8",
        rubro="LIBRERIA, PAP. Y UTILES OFICINA",
        clase="MARCADORES",
        item="MARCADORES PERMANENTES",
        descripcion="Marcadores permanentes de colores",
        especificaciones_tecnicas="MARCADORES PUNTA FINA COLORES SURTIDOS CAJA X 12",
        presentacion="Caja x 12 unidades"
    ),
    Articulo(
        codigo_sum="199023",
        codigo="2.9.2-1428.9",
        rubro="LIBRERIA, PAP. Y UTILES OFICINA",
        clase="PAPEL",
        item="PAPEL A4",
        descripcion="Papel A4 de 80 gramos",
        especificaciones_tecnicas="PAPEL A4 80 GR. RESMA X 500 HOJAS",
        presentacion="Resma x 500 hojas"
    ),
    Articulo(
        codigo_sum="199024",
        codigo="2.9.2-1428.10",
        rubro="LIBRERIA, PAP. Y UTILES OFICINA",
        clase="BOLÍGRAFOS",
        item="BOLÍGRAFOS BIC",
        descripcion="Bolígrafos azules marca BIC",
        especificaciones_tecnicas="BOLÍGRAFOS AZUL CAJA X 50 UNIDADES",
        presentacion="Caja x 50 unidades"
    ),
]

db.add_all(articulos)
db.commit()

print(f"✓ {len(articulos)} artículos creados")

# Crear requerimiento de prueba
requerimiento = Requerimiento(
    nombre="Requerimiento de Prueba - Junio 2026",
    descripcion="Requerimiento inicial para pruebas del sistema"
)
db.add(requerimiento)
db.commit()

# Agregar artículos al requerimiento
detalles = [
    DetalleRequerimiento(requerimiento_id=requerimiento.id, articulo_id=articulos[0].id, cantidad=10),
    DetalleRequerimiento(requerimiento_id=requerimiento.id, articulo_id=articulos[1].id, cantidad=5),
    DetalleRequerimiento(requerimiento_id=requerimiento.id, articulo_id=articulos[2].id, cantidad=3),
    DetalleRequerimiento(requerimiento_id=requerimiento.id, articulo_id=articulos[3].id, cantidad=2),
]

db.add_all(detalles)
db.commit()

print(f"✓ Requerimiento creado con {len(detalles)} artículos")

# Crear proveedores
proveedores = [
    Proveedor(
        requerimiento_id=requerimiento.id,
        nombre="Proveedor A - Distribuidora Central",
        cuit="20-12345678-9"
    ),
    Proveedor(
        requerimiento_id=requerimiento.id,
        nombre="Proveedor B - Mayorista del Sur",
        cuit="20-87654321-5"
    ),
    Proveedor(
        requerimiento_id=requerimiento.id,
        nombre="Proveedor C - Importadora Rápida",
        cuit="20-11223344-2"
    ),
]

db.add_all(proveedores)
db.commit()

print(f"✓ {len(proveedores)} proveedores creados")

# Crear precios de prueba
precios = [
    # Proveedor A
    PrecioProveedor(proveedor_id=proveedores[0].id, articulo_id=articulos[0].id, precio_unitario=25.50),
    PrecioProveedor(proveedor_id=proveedores[0].id, articulo_id=articulos[1].id, precio_unitario=12.75),
    PrecioProveedor(proveedor_id=proveedores[0].id, articulo_id=articulos[2].id, precio_unitario=45.00),
    PrecioProveedor(proveedor_id=proveedores[0].id, articulo_id=articulos[3].id, precio_unitario=320.00),
    
    # Proveedor B
    PrecioProveedor(proveedor_id=proveedores[1].id, articulo_id=articulos[0].id, precio_unitario=24.80),
    PrecioProveedor(proveedor_id=proveedores[1].id, articulo_id=articulos[1].id, precio_unitario=13.50),
    PrecioProveedor(proveedor_id=proveedores[1].id, articulo_id=articulos[2].id, precio_unitario=43.75),
    PrecioProveedor(proveedor_id=proveedores[1].id, articulo_id=articulos[3].id, precio_unitario=315.00),
    
    # Proveedor C
    PrecioProveedor(proveedor_id=proveedores[2].id, articulo_id=articulos[0].id, precio_unitario=26.00),
    PrecioProveedor(proveedor_id=proveedores[2].id, articulo_id=articulos[1].id, precio_unitario=12.25),
    PrecioProveedor(proveedor_id=proveedores[2].id, articulo_id=articulos[2].id, precio_unitario=46.50),
    PrecioProveedor(proveedor_id=proveedores[2].id, articulo_id=articulos[3].id, precio_unitario=330.00),
]

db.add_all(precios)
db.commit()

print(f"✓ {len(precios)} precios de proveedores creados")

print()
print("=" * 50)
print("✅ Datos de prueba cargados exitosamente")
print("=" * 50)
print()
print("Puedes acceder a la aplicación en: http://localhost:8080")
print()

db.close()
