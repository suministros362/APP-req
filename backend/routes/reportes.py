from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from sqlalchemy import func
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from fpdf import FPDF
import sys
import os
import tempfile
from io import BytesIO

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from database import (
    get_db, Requerimiento, DetalleRequerimiento, Articulo, 
    Proveedor, PrecioProveedor
)

router = APIRouter()

# ===== FUNCIONES AUXILIARES =====

def obtener_datos_requerimiento(requerimiento_id: int, db: Session):
    """Obtener todos los datos de un requerimiento con precios"""
    requerimiento = db.query(Requerimiento).filter(Requerimiento.id == requerimiento_id).first()
    if not requerimiento:
        return None
    
    detalles = db.query(DetalleRequerimiento).filter(
        DetalleRequerimiento.requerimiento_id == requerimiento_id
    ).all()
    
    proveedores = db.query(Proveedor).filter(Proveedor.requerimiento_id == requerimiento_id).all()
    
    datos = {
        "requerimiento": requerimiento,
        "detalles": [],
        "proveedores": []
    }
    
    # Procesar cada detalle
    for detalle in detalles:
        articulo = db.query(Articulo).filter(Articulo.id == detalle.articulo_id).first()
        precios_articulo = []
        precio_total_proveedor = 0
        cantidad_proveedores_con_precio = 0
        
        for proveedor in proveedores:
            precio_prov = db.query(PrecioProveedor).filter(
                PrecioProveedor.proveedor_id == proveedor.id,
                PrecioProveedor.articulo_id == detalle.articulo_id
            ).first()
            
            if precio_prov:
                precios_articulo.append({
                    "proveedor_id": proveedor.id,
                    "proveedor_nombre": proveedor.nombre,
                    "precio_unitario": precio_prov.precio_unitario,
                    "precio_total": precio_prov.precio_unitario * detalle.cantidad
                })
                precio_total_proveedor += precio_prov.precio_unitario
                cantidad_proveedores_con_precio += 1
            else:
                precios_articulo.append({
                    "proveedor_id": proveedor.id,
                    "proveedor_nombre": proveedor.nombre,
                    "precio_unitario": None,
                    "precio_total": None
                })
        
        precio_promedio = (precio_total_proveedor / cantidad_proveedores_con_precio 
                          if cantidad_proveedores_con_precio > 0 else 0)
        
        datos["detalles"].append({
            "id": detalle.id,
            "articulo": articulo,
            "cantidad": detalle.cantidad,
            "precios": precios_articulo,
            "precio_promedio": precio_promedio,
            "precio_total_promedio": precio_promedio * detalle.cantidad
        })
    
    datos["proveedores"] = [
        {
            "id": p.id,
            "nombre": p.nombre,
            "cuit": p.cuit
        } for p in proveedores
    ]
    
    return datos

# ===== GENERAR EXCEL =====

def generar_excel_planilla_total(requerimiento_id: int, db: Session):
    """Generar Excel con planilla de total"""
    datos = obtener_datos_requerimiento(requerimiento_id, db)
    if not datos:
        return None
    
    wb = Workbook()
    ws = wb.active
    ws.title = "Planilla Total"
    
    # Estilos
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=12)
    border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    borde_grueso = Border(
    left=Side(style='thick'),
    right=Side(style='thick'),
    top=Side(style='thick'),
    bottom=Side(style='thick')
    )

    # Encabezado
    ws['A1'] = "PLANILLA DE TOTAL - SOLICITUD DE ADQUISICIÓN"
    ws['A1'].font = Font(bold=True, size=14)
    ws['A1'].border = borde_grueso
    ws.merge_cells('A1:J1')
    
    ws['A2'] = f"Requerimiento: {datos['requerimiento'].nombre}"
    ws['A2'].border = borde_grueso
    ws.merge_cells('A2:J2')
    
    # Títulos de columnas
    titulos = ["Codigo_SUM", "Nº Catálogo", "Rubro","Clase","Item","Descripción","Especificaciones Técnicas", "Cantidad", "Precio Promedio", "Precio Total", "Proveedor Min."]
    for idx, titulo in enumerate(titulos, start=1):
        cell = ws.cell(row=4, column=idx, value=titulo)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = border
    
    # Datos
    total_general = 0
    for idx, detalle in enumerate(datos["detalles"], start=5):
        ws.cell(row=idx, column=1, value=detalle["articulo"].codigo_sum).border = border
        ws.cell(row=idx, column=2, value=detalle["articulo"].codigo).border = border
        ws.cell(row=idx, column=3, value=detalle["articulo"].rubro).border = border
        ws.cell(row=idx, column=4, value=detalle["articulo"].clase).border = border
        ws.cell(row=idx, column=5, value=detalle["articulo"].item).border = border
        ws.cell(row=idx, column=6, value=detalle["articulo"].descripcion).border = border
        ws.cell(row=idx, column=7, value=detalle["articulo"].especificaciones_tecnicas).border = border
        ws.cell(row=idx, column=8, value=detalle["cantidad"]).border = border
        ws.cell(row=idx, column=9, value=detalle["precio_promedio"]).border = border
        ws.cell(row=idx, column=10, value=detalle["precio_total_promedio"]).border = border
        
        proveedor_min = min((p["proveedor_nombre"] for p in detalle["precios"] if p["precio_unitario"]), default="N/A")
        ws.cell(row=idx, column=11, value=proveedor_min).border = border
        
        total_general += detalle["precio_total_promedio"]
    
    # Totales
    ultima_fila = len(datos["detalles"]) + 5
    ws.cell(row=ultima_fila, column=9, value="TOTAL:").font = Font(bold=True)
    ws.cell(row=ultima_fila, column=10, value=total_general).font = Font(bold=True)
    
    ws.column_dimensions['A'].width = 15
    ws.column_dimensions['B'].width = 17
    ws.column_dimensions['C'].width = 20
    ws.column_dimensions['D'].width = 20
    ws.column_dimensions['E'].width = 25
    ws.column_dimensions['F'].width = 20
    ws.column_dimensions['G'].width = 30
    ws.column_dimensions['H'].width = 12
    ws.column_dimensions['I'].width = 20
    ws.column_dimensions['J'].width = 18
    ws.column_dimensions['K'].width = 20
    
    for row in ws.iter_rows():
        for cell in row:
            cell.alignment = Alignment(
                horizontal='center',
                vertical='center',
                wrap_text=True
            )

    return wb

def generar_excel_requerimiento(requerimiento_id: int, db: Session):
    """Generar Excel con planilla de requerimiento"""
    datos = obtener_datos_requerimiento(requerimiento_id, db)
    if not datos:
        return None
    
    wb = Workbook()
    ws = wb.active
    ws.title = "Requerimiento"
    
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=11)
    border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    borde_grueso = Border(
    left=Side(style='thick'),
    right=Side(style='thick'),
    top=Side(style='thick'),
    bottom=Side(style='thick')
    )
    
    
    ws['A1'] = "PLANILLA DE REQUERIMIENTO"
    ws['A1'].font = Font(bold=True, size=14)
    ws['A1'].border = borde_grueso
    ws.merge_cells('A1:E1')
    
    ws['A2'] = f"Requerimiento: {datos['requerimiento'].nombre}"
    ws['A2'].border = borde_grueso
    ws.merge_cells('A2:E2')
    
    titulos = ["Renglón", "Nº Catálogo", "Elemento y Características", "Cantidad", "Precio Unitario (Promedio)", "Precio Total (*)"]
    for idx, titulo in enumerate(titulos, start=1):
        cell = ws.cell(row=4, column=idx, value=titulo)
        cell.fill = header_fill
        cell.font = header_font
        cell.border = border
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    
    total_general = 0
    for renglon, detalle in enumerate(datos["detalles"], start=1):
        fila = renglon + 4
        ws.cell(row=fila, column=1, value=renglon).border = border
        ws.cell(row=fila, column=2, value=detalle["articulo"].codigo).border = border
        ws.cell(row=fila, column=3, value=detalle["articulo"].especificaciones_tecnicas).border = border
        ws.cell(row=fila, column=4, value=detalle["cantidad"]).border = border
        ws.cell(row=fila, column=5, value=round(detalle["precio_promedio"], 2)).border = border
        ws.cell(row=fila, column=6, value=round(detalle["precio_total_promedio"], 2)).border = border
        
        total_general += detalle["precio_total_promedio"]
    
    ultima_fila = len(datos["detalles"]) + 5
    ws.cell(row=ultima_fila, column=5, value="TOTAL:").font = Font(bold=True)
    ws.cell(row=ultima_fila, column=6, value=round(total_general, 2)).font = Font(bold=True)
    
    ws.column_dimensions['A'].width = 10
    ws.column_dimensions['B'].width = 15
    ws.column_dimensions['C'].width = 35
    ws.column_dimensions['D'].width = 12
    ws.column_dimensions['E'].width = 20
    ws.column_dimensions['F'].width = 18
    
    for row in ws.iter_rows():
        for cell in row:
            cell.alignment = Alignment(
                horizontal='center',
                vertical='center',
                wrap_text=True
            )

    return wb

def generar_excel_detalles_tecnicos(requerimiento_id: int, db: Session):
    """Generar Excel con planilla de detalles técnicos"""
    datos = obtener_datos_requerimiento(requerimiento_id, db)
    if not datos:
        return None
    
    wb = Workbook()
    ws = wb.active
    ws.title = "Detalles Técnicos"
    
    header_fill = PatternFill(start_color="70AD47", end_color="70AD47", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=11)
    border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    borde_grueso = Border(
    left=Side(style='thick'),
    right=Side(style='thick'),
    top=Side(style='thick'),
    bottom=Side(style='thick')
    )
    
    ws['A1'] = "PLANILLA DE DETALLES TÉCNICOS"
    ws['A1'].font = Font(bold=True, size=14)
    ws['A1'].border = borde_grueso
    ws.merge_cells('A1:D1')
    
    ws['A2'] = f"Requerimiento: {datos['requerimiento'].nombre}"
    ws['A2'].border = borde_grueso
    ws.merge_cells('A2:D2')
    
    titulos = ["Renglón", "Nº Catálogo", "Elemento y Características", "Unidad de Medida", "Cantidad"]
    for idx, titulo in enumerate(titulos, start=1):
        cell = ws.cell(row=4, column=idx, value=titulo)
        cell.fill = header_fill
        cell.font = header_font
        cell.border = border
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    
    for renglon, detalle in enumerate(datos["detalles"], start=1):
        fila = renglon + 4
        ws.cell(row=fila, column=1, value=renglon).border = border
        ws.cell(row=fila, column=2, value=detalle["articulo"].codigo).border = border
        ws.cell(row=fila, column=3, value=detalle["articulo"].especificaciones_tecnicas).border = border
        ws.cell(row=fila, column=4, value=detalle["articulo"].presentacion).border = border
        ws.cell(row=fila, column=5, value=detalle["cantidad"]).border = border
    
    ws.column_dimensions['A'].width = 10
    ws.column_dimensions['B'].width = 15
    ws.column_dimensions['C'].width = 35
    ws.column_dimensions['D'].width = 20
    ws.column_dimensions['E'].width = 12
    
    for row in ws.iter_rows():
        for cell in row:
            cell.alignment = Alignment(
                horizontal='center',
                vertical='center',
                wrap_text=True
            )

    return wb

@router.get("/generar-planilla-total/{requerimiento_id}")
async def descargar_planilla_total(requerimiento_id: int, db: Session = Depends(get_db)):
    """Descargar planilla de total en Excel"""
    wb = generar_excel_planilla_total(requerimiento_id, db)
    if not wb:
        raise HTTPException(status_code=404, detail="Requerimiento no encontrado")
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx") as tmp:
        wb.save(tmp.name)
        return FileResponse(tmp.name, filename=f"planilla_total_{requerimiento_id}.xlsx")

@router.get("/generar-requerimiento/{requerimiento_id}")
async def descargar_requerimiento(requerimiento_id: int, db: Session = Depends(get_db)):
    """Descargar planilla de requerimiento en Excel"""
    wb = generar_excel_requerimiento(requerimiento_id, db)
    if not wb:
        raise HTTPException(status_code=404, detail="Requerimiento no encontrado")
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx") as tmp:
        wb.save(tmp.name)
        return FileResponse(tmp.name, filename=f"requerimiento_{requerimiento_id}.xlsx")

@router.get("/generar-detalles-tecnicos/{requerimiento_id}")
async def descargar_detalles_tecnicos(requerimiento_id: int, db: Session = Depends(get_db)):
    """Descargar planilla de detalles técnicos en Excel"""
    wb = generar_excel_detalles_tecnicos(requerimiento_id, db)
    if not wb:
        raise HTTPException(status_code=404, detail="Requerimiento no encontrado")
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx") as tmp:
        wb.save(tmp.name)
        return FileResponse(tmp.name, filename=f"detalles_tecnicos_{requerimiento_id}.xlsx")

@router.get("/generar-nota-solicitud/{requerimiento_id}")
async def descargar_nota_solicitud_pdf(requerimiento_id: int, db: Session = Depends(get_db)):
    """Generar nota de solicitud en PDF"""
    datos = obtener_datos_requerimiento(requerimiento_id, db)
    if not datos:
        raise HTTPException(status_code=404, detail="Requerimiento no encontrado")
    
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "NOTA DE SOLICITUD DE REQUERIMIENTO", ln=True, align="C")
    
    pdf.set_font("Arial", "", 11)
    pdf.ln(5)
    pdf.cell(0, 8, f"Requerimiento: {datos['requerimiento'].nombre}", ln=True)
    pdf.cell(0, 8, f"Descripción: {datos['requerimiento'].descripcion}", ln=True)
    pdf.ln(3)
    
    pdf.set_font("Arial", "B", 11)
    pdf.cell(20, 8, "Renglón")
    pdf.cell(25, 8, "Código")
    pdf.cell(70, 8, "Descripción", border=1)
    pdf.cell(20, 8, "Cantidad")
    pdf.cell(25, 8, "Precio Unit.")
    pdf.cell(25, 8, "Precio Total")
    pdf.ln()
    
    pdf.set_font("Arial", "", 9)
    total_general = 0
    for renglon, detalle in enumerate(datos["detalles"], start=1):
        pdf.cell(20, 7, str(renglon))
        pdf.cell(25, 7, detalle["articulo"].codigo)
        pdf.multi_cell(70, 7, detalle["articulo"].especificaciones_tecnicas, border=1, max_line_height=7)
        y = pdf.get_y()
        pdf.set_y(y-7)
        pdf.cell(20, 7, str(detalle["cantidad"]))
        pdf.cell(25, 7, f"${detalle['precio_promedio']:.2f}")
        pdf.cell(25, 7, f"${detalle['precio_total_promedio']:.2f}")
        pdf.ln(7)
        total_general += detalle["precio_total_promedio"]
    
    pdf.ln(3)
    pdf.set_font("Arial", "B", 11)
    pdf.cell(180, 8, f"TOTAL: ${total_general:.2f}", align="R", border="T")
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        pdf.output(tmp.name)
        return FileResponse(tmp.name, filename=f"nota_solicitud_{requerimiento_id}.pdf")

@router.get("/{requerimiento_id}")
async def obtener_datos_reportes(requerimiento_id: int, db: Session = Depends(get_db)):
    """Obtener datos completos para generar reportes"""
    datos = obtener_datos_requerimiento(requerimiento_id, db)
    if not datos:
        raise HTTPException(status_code=404, detail="Requerimiento no encontrado")
    
    return datos
