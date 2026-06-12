"""
Script para crear un archivo Excel de ejemplo para importación de artículos
Ejecutar: python create_sample_excel.py (desde el directorio backend)
"""

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment

# Crear nuevo libro
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Artículos"

# Estilos
header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
header_font = Font(bold=True, color="FFFFFF", size=11)

# Encabezados
encabezados = [
    "Código SUM",
    "Código",
    "Rúbro",
    "Clase",
    "Item",
    "DESCRIPCIÓN",
    "ESPECIFICACIONES TECNICAS",
    "PRESENTACION"
]

for col, encabezado in enumerate(encabezados, start=1):
    cell = ws.cell(row=1, column=col, value=encabezado)
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

# Datos de ejemplo
datos = [
    [
        "199025",
        "2.9.2-1428.11",
        "LIBRERIA, PAP. Y UTILES OFICINA",
        "CUADERNOS",
        "CUADERNOS TAPA BLANDA",
        "Cuadernos de 100 hojas tapa blanda",
        "CUADERNOS 100 HOJAS RAYADAS TAPA BLANDA",
        "Caja x 10 unidades"
    ],
    [
        "199026",
        "2.9.2-1428.12",
        "LIBRERIA, PAP. Y UTILES OFICINA",
        "LAPICERAS",
        "LAPICERAS PLASTICAS",
        "Lapiceras plásticas azules",
        "LAPICERAS PLASTICAS AZUL CAJA X 100",
        "Caja x 100 unidades"
    ],
    [
        "199027",
        "2.9.2-1428.13",
        "LIBRERIA, PAP. Y UTILES OFICINA",
        "PEGAMENTO",
        "PEGAMENTO VINILICO",
        "Pegamento vinílico blanco",
        "PEGAMENTO VINILICO 1000 ML BOTELLA",
        "Botella x 1000 ml"
    ],
    [
        "199028",
        "2.9.2-1428.14",
        "LIBRERIA, PAP. Y UTILES OFICINA",
        "TIJERAS",
        "TIJERAS ESCOLARES",
        "Tijeras escolares de acero inoxidable",
        "TIJERAS ESCOLARES ACERO INOXIDABLE 15 CM",
        "Caja x 12 unidades"
    ],
    [
        "199029",
        "2.9.2-1428.15",
        "LIBRERIA, PAP. Y UTILES OFICINA",
        "CARPETAS",
        "CARPETAS PLASTICAS",
        "Carpetas plásticas de colores",
        "CARPETAS PLASTICAS COLORES SURTIDOS OFICIO",
        "Caja x 50 unidades"
    ],
]

# Agregar datos
for fila, dato in enumerate(datos, start=2):
    for col, valor in enumerate(dato, start=1):
        cell = ws.cell(row=fila, column=col, value=valor)
        cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)

# Ajustar ancho de columnas
ws.column_dimensions['A'].width = 15
ws.column_dimensions['B'].width = 15
ws.column_dimensions['C'].width = 30
ws.column_dimensions['D'].width = 20
ws.column_dimensions['E'].width = 20
ws.column_dimensions['F'].width = 30
ws.column_dimensions['G'].width = 40
ws.column_dimensions['H'].width = 20

# Ajustar alto de encabezado
ws.row_dimensions[1].height = 40

# Guardar
wb.save("../articulos_ejemplo.xlsx")
print("✓ Archivo 'articulos_ejemplo.xlsx' creado exitosamente")
print("  Ubicación: D:\\rosamudio\\Desktop\\APP-req\\articulos_ejemplo.xlsx")
print()
print("Este archivo puedes importarlo directamente desde la aplicación")
print("en la Sección 1: Gestión de Artículos")
