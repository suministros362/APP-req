# 🚀 Guía Rápida - Sistema de Solicitud de Adquisiciones

## ⚡ Inicio Rápido (5 minutos)

### Opción 1: Windows (Recomendado)
```bash
# Haz doble clic en:
iniciar.bat
```

El script automáticamente:
- Instala dependencias Python
- Inicia el backend en http://localhost:8000
- Inicia el frontend en http://localhost:8080

Luego abre tu navegador en: **http://localhost:8080**

### Opción 2: Manual (Windows, Mac, Linux)

**Terminal 1 - Backend:**
```bash
cd backend
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
python -m http.server 8080
```

Abre tu navegador: **http://localhost:8080**

---

## 📋 Cargar Datos de Prueba

La base de datos viene vacía. Para cargar datos de ejemplo:

```bash
cd backend
python seed_data.py
```

Esto crea:
- ✅ 5 artículos de ejemplo
- ✅ 1 requerimiento con 4 artículos
- ✅ 3 proveedores
- ✅ 12 precios diferentes

---

## 📁 Importar Artículos desde Excel

1. Se genera automáticamente: `articulos_ejemplo.xlsx`
2. En la app, ve a **Sección 1: Gestión de Artículos**
3. Haz clic en **"📥 Importar Excel"**
4. Selecciona el archivo Excel
5. ¡Listo! Los artículos se importan

### Formato requerido del Excel:
| Columna | Contenido |
|---------|-----------|
| A | Código SUM |
| B | Código |
| C | Rúbro |
| D | Clase |
| E | Item |
| F | Descripción |
| G | Especificaciones Técnicas |
| H | Presentación |

---

## 🎯 Flujo de Uso Paso a Paso

### 1️⃣ Sección 1: Gestión de Artículos
- **Crear Artículo**: Haz clic en "➕ Nuevo Artículo"
- **Importar desde Excel**: Haz clic en "📥 Importar Excel"
- **Buscar**: Usa la barra de búsqueda
- **Editar**: Haz clic en el botón ✏️
- **Eliminar**: Haz clic en el botón 🗑️

### 2️⃣ Sección 2: Crear Requerimientos
- **Nombre**: Dale un nombre al requerimiento (ej: "Compra Junio 2026")
- **Descripción**: Opcional, descripción del requerimiento
- **Agregar Artículos**: 
  - Haz clic en "➕ Agregar Artículo"
  - Selecciona el artículo
  - Ingresa la cantidad
  - Haz clic en "💾 Crear Requerimiento"

### 3️⃣ Sección 3: Gestión de Proveedores
- **Seleccionar Requerimiento**: Elige uno de la lista
- **Haz clic en "Cargar Proveedores"**
- **Agregar Proveedor**:
  - Nombre: Nombre de la empresa
  - CUIT: Formato XX-XXXXXXXX-X
  - Haz clic en "➕ Crear Proveedor"
- **Cargar Precios**:
  - Selecciona el proveedor
  - Ingresa el precio de cada artículo
  - Haz clic en "💾 Guardar" para cada precio

### 4️⃣ Sección 4: Generar Reportes
- **Selecciona el Requerimiento**
- **Elige qué descargar**:
  - 📊 **Planilla Total** (Excel) - Resumen de precios totales
  - 📋 **Requerimiento** (Excel) - Detalle con especificaciones
  - 🔧 **Detalles Técnicos** (Excel) - Características técnicas
  - 📄 **Nota de Solicitud** (PDF) - Documento formal

---

## 🔍 Solución de Problemas

### ❌ "Port already in use" (Puerto en uso)
```bash
# Cambiar puerto FastAPI a 8001:
python -m uvicorn main:app --host 0.0.0.0 --port 8001

# Cambiar puerto Frontend a 8081:
python -m http.server 8081
```

### ❌ "Module not found" (Módulo no encontrado)
```bash
# Reinstalar dependencias:
cd backend
pip install -r requirements.txt
```

### ❌ "Permission denied" (Permiso denegado)
En Linux/Mac:
```bash
chmod +x iniciar.sh
./iniciar.sh
```

### ❌ Python no encontrado
Asegúrate que Python 3.11+ esté instalado:
```bash
python --version
# o
python3 --version
```

---

## 📞 Funciones Principales

### Artículos
| Función | Botón | Atajo |
|---------|-------|-------|
| Crear | ➕ Nuevo Artículo | - |
| Importar | 📥 Importar Excel | - |
| Buscar | 🔍 Barra de búsqueda | - |
| Editar | ✏️ | - |
| Eliminar | 🗑️ | - |

### Requerimientos
| Función | Botón | Atajo |
|---------|-------|-------|
| Crear | ✅ Crear Requerimiento | - |
| Ver | 👁️ | - |
| Eliminar | 🗑️ | - |

### Proveedores
| Función | Botón | Atajo |
|---------|-------|-------|
| Crear | ➕ Crear Proveedor | - |
| Agregar Precio | 💾 Guardar | - |
| Eliminar | 🗑️ | - |

### Reportes
| Reporte | Formato | Descarga |
|---------|---------|----------|
| Planilla Total | Excel | 📥 |
| Requerimiento | Excel | 📥 |
| Detalles Técnicos | Excel | 📥 |
| Nota de Solicitud | PDF | 📥 |

---

## 💾 Base de Datos

Los datos se guardan automáticamente en: `app.db`

### Tablas principales:
- **articulos** - Catálogo de productos
- **requerimientos** - Solicitudes de compra
- **detalles_requerimiento** - Items en cada solicitud
- **proveedores** - Información de proveedores
- **precios_proveedor** - Precios por artículo y proveedor

---

## 🎨 Características de la Interfaz

✨ **Diseño Moderno**
- Navbar con navegación entre secciones
- Cards interactivas con efectos hover
- Diseño responsivo (PC, tablet, móvil)

🔔 **Notificaciones**
- Globos de éxito (verde)
- Globos de error (rojo)
- Globos de información (azul)

📱 **Responsivo**
- Se adapta a cualquier tamaño de pantalla
- Menú desplegable en móvil
- Tablas con scroll horizontal en móvil

---

## 🔐 Notas de Seguridad

- La aplicación usa SQLite (base de datos local)
- No se conecta a internet
- Los datos se guardan en la carpeta del proyecto
- No hay autenticación (desarrollo local)

---

## 📚 Ayuda Adicional

Para más información, consulta:
- 📖 **README.md** - Documentación completa
- 🔌 **API**: http://localhost:8000/docs (Swagger UI)
- 📊 **Datos**: Los datos se guardan en `app.db`

---

## 🎓 Ejemplos de Uso

### Ejemplo 1: Crear requerimiento simple
1. **Sección 1**: Importa artículos desde Excel
2. **Sección 2**: Crea "Requerimiento Mayo 2026"
   - Selecciona 3 artículos
   - Ingresa cantidades (10, 5, 3)
3. **Sección 3**: Agrega 2 proveedores
   - Carga precios para cada artículo
4. **Sección 4**: Descarga Planilla Total

### Ejemplo 2: Comparar precios de proveedores
1. **Sección 3**: Carga múltiples proveedores
2. **Ingresa precios diferentes** para cada uno
3. **Sección 4**: Descarga "Planilla Total"
   - El sistema calcula automáticamente el promedio
   - Muestra el proveedor con mejor precio

---

**¡Listo! Ya estás preparado para usar el sistema.** 🎉

Cualquier pregunta, consulta la documentación o verifica los logs en la terminal.
