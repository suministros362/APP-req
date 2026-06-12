# Sistema de Solicitud de Adquisiciones

Sistema moderno para gestionar artículos, crear requerimientos, cargar precios de proveedores y generar reportes en Excel y PDF.

## Características

✅ **Sección 1: Gestión de Artículos**
- Crear, editar y eliminar artículos
- Importar artículos desde Excel
- Búsqueda y filtrado de artículos
- Almacenamiento con: Código SUM, Código, Rubro, Clase, Item, Descripción, Especificaciones Técnicas, Presentación

✅ **Sección 2: Crear Requerimientos**
- Seleccionar artículos y especificar cantidades
- Crear requerimientos con múltiples artículos
- Ver y gestionar requerimientos creados

✅ **Sección 3: Gestión de Proveedores**
- Agregar proveedores con nombre y CUIT
- Cargar precios por artículo y proveedor
- Gestionar múltiples proveedores por requerimiento

✅ **Sección 4: Generar Reportes**
- Descargar **Planilla de Total** en Excel
- Descargar **Planilla de Requerimiento** en Excel
- Descargar **Planilla de Detalles Técnicos** en Excel
- Generar **Nota de Solicitud** en PDF
- Visualización de precios promedio y totales

## Estructura del Proyecto

```
APP-req/
├── backend/
│   ├── main.py              # Servidor FastAPI
│   ├── database.py          # Modelos SQLAlchemy + BD SQLite
│   ├── requirements.txt     # Dependencias Python
│   └── routes/              # Endpoints API
│       ├── articulos.py
│       ├── requerimientos.py
│       ├── proveedores.py
│       └── reportes.py
├── frontend/
│   ├── index.html           # Página principal
│   ├── css/style.css        # Estilos Bootstrap personalizado
│   └── js/
│       ├── app.js           # Funciones globales
│       ├── articulos.js     # Lógica Sección 1
│       ├── requerimientos.js # Lógica Sección 2
│       ├── proveedores.js   # Lógica Sección 3
│       └── reportes.js      # Lógica Sección 4
└── app.db                   # Base de datos SQLite
```

## Instalación y Ejecución

### 1. Instalar dependencias Python

```bash
cd backend
pip install -r requirements.txt
```

### 2. Ejecutar el servidor FastAPI

```bash
cd backend
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

### 3. Ejecutar el servidor del frontend

```bash
cd frontend
python -m http.server 8080
```

### 4. Acceder a la aplicación

Abre tu navegador e ingresa a:
```
http://localhost:8080
```

## API Endpoints

### Artículos
- `GET /api/articulos/` - Listar artículos
- `GET /api/articulos/{id}` - Obtener artículo específico
- `POST /api/articulos/` - Crear nuevo artículo
- `PUT /api/articulos/{id}` - Actualizar artículo
- `DELETE /api/articulos/{id}` - Eliminar artículo
- `POST /api/articulos/importar-excel/` - Importar desde Excel

### Requerimientos
- `GET /api/requerimientos/` - Listar requerimientos
- `GET /api/requerimientos/{id}` - Obtener requerimiento con detalles
- `POST /api/requerimientos/` - Crear requerimiento
- `PUT /api/requerimientos/{id}` - Actualizar requerimiento
- `DELETE /api/requerimientos/{id}` - Eliminar requerimiento
- `POST /api/requerimientos/{id}/agregar-articulo` - Agregar artículo
- `DELETE /api/requerimientos/{id}/eliminar-articulo/{articulo_id}` - Eliminar artículo

### Proveedores
- `GET /api/proveedores/requerimiento/{id}` - Listar proveedores
- `GET /api/proveedores/{id}` - Obtener proveedor con precios
- `POST /api/proveedores/` - Crear proveedor
- `DELETE /api/proveedores/{id}` - Eliminar proveedor
- `POST /api/proveedores/{id}/agregar-precio` - Agregar precio
- `DELETE /api/proveedores/{id}/eliminar-precio/{articulo_id}` - Eliminar precio

### Reportes
- `GET /api/reportes/{id}` - Obtener datos para reportes
- `GET /api/reportes/generar-planilla-total/{id}` - Descargar Excel (Total)
- `GET /api/reportes/generar-requerimiento/{id}` - Descargar Excel (Requerimiento)
- `GET /api/reportes/generar-detalles-tecnicos/{id}` - Descargar Excel (Detalles)
- `GET /api/reportes/generar-nota-solicitud/{id}` - Descargar PDF (Nota)

## Base de Datos

La aplicación utiliza SQLite con las siguientes tablas:

- **articulos** - Catálogo de artículos disponibles
- **requerimientos** - Solicitudes de compra creadas
- **detalles_requerimiento** - Artículos incluidos en cada requerimiento
- **proveedores** - Proveedores registrados
- **precios_proveedor** - Precios de artículos por proveedor

## Tecnologías Utilizadas

### Backend
- **FastAPI** - Framework web moderno y rápido
- **SQLAlchemy** - ORM para manejo de base de datos
- **SQLite** - Base de datos embebida
- **Uvicorn** - Servidor ASGI
- **openpyxl** - Generación de archivos Excel
- **fpdf2** - Generación de archivos PDF

### Frontend
- **Bootstrap 5** - Framework CSS responsivo
- **Font Awesome 6** - Iconos
- **Toastr.js** - Notificaciones elegantes
- **JavaScript Vanilla** - Interactividad sin dependencias externas

## Características UI/UX

✨ **Interfaz Moderna**
- Diseño limpio y responsivo
- Navbar fija con navegación de secciones
- Cards interactivas con efectos hover
- Notificaciones toast para feedback del usuario

🎨 **Estilos Personalizados**
- Gradientes en botones
- Efectos de transición suave
- Animaciones de entrada de secciones
- Scrollbar personalizado
- Tema de colores consistente

📱 **Responsivo**
- Adaptable a dispositivos móviles
- Menú colapsable en dispositivos pequeños
- Tablas con scroll horizontal en móvil

## Flujo de Uso

1. **Cargar Artículos**
   - Ir a "Sección 1: Gestión de Artículos"
   - Importar desde Excel o crear manualmente
   - El sistema valida códigos duplicados

2. **Crear Requerimiento**
   - Ir a "Sección 2: Crear Requerimientos"
   - Seleccionar artículos y cantidades
   - Crear el requerimiento

3. **Cargar Proveedores**
   - Ir a "Sección 3: Gestión de Proveedores"
   - Seleccionar el requerimiento
   - Agregar proveedores (nombre y CUIT)
   - Ingresar precios por artículo

4. **Generar Reportes**
   - Ir a "Sección 4: Generar Reportes"
   - Seleccionar el requerimiento
   - Descargar Excel o PDF según necesidad

## Formato de Importación Excel

Para importar artículos, el archivo Excel debe tener estas columnas:
1. Código SUM
2. Código
3. Rubro
4. Clase
5. Item
6. Descripción
7. Especificaciones Técnicas
8. Presentación

Ejemplo:
```
199020 | 2.9.2-1428.6 | LIBRERIA | BANDAS ELASTICAS | ... | Descripción | Especif. Técnicas | Pack 100gr
```

## Contacto y Soporte

Para reportar errores o sugerencias, contacta al administrador del sistema.

---

**Versión:** 1.0.0  
**Última actualización:** 2026-06-11
