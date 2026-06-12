// ===== SECCIÓN 1: ARTÍCULOS =====

let articulosGlobal = [];

/**
 * Cargar artículos desde la API
 */
async function cargarArticulos() {
    try {
        articulosGlobal = await apiGet("/articulos/");
        mostrarTablaArticulos(articulosGlobal);
    } catch (error) {
        console.error("Error al cargar artículos:", error);
    }
}

/**
 * Mostrar tabla de artículos
 */
function mostrarTablaArticulos(articulos) {
    const tbody = document.getElementById("cuerpoTablaArticulos");
    tbody.innerHTML = "";

    if (articulos.length === 0) {
        tbody.innerHTML = `<tr><td colspan="6" class="text-center text-muted">No hay artículos registrados</td></tr>`;
        return;
    }

    articulos.forEach(articulo => {
        const fila = document.createElement("tr");
        fila.innerHTML = `
            <td><strong>${articulo.codigo_sum}</strong></td>
            <td>${articulo.codigo}</td>
            <td>${articulo.descripcion}</td>
            <td><small>${articulo.especificaciones_tecnicas}</small></td>
            <td>${articulo.presentacion}</td>
            <td>
                <button class="btn btn-warning btn-sm" onclick="editarArticulo(${articulo.id})" title="Editar">
                    <i class="fas fa-edit"></i>
                </button>
                <button class="btn btn-danger btn-sm" onclick="eliminarArticulo(${articulo.id})" title="Eliminar">
                    <i class="fas fa-trash"></i>
                </button>
            </td>
        `;
        tbody.appendChild(fila);
    });
}

/**
 * Filtrar artículos
 */
document.getElementById("filtroArticulos")?.addEventListener("keyup", function (e) {
    const filtro = e.target.value.toLowerCase();
    const articulosFiltrados = articulosGlobal.filter(a =>
        a.codigo_sum.toLowerCase().includes(filtro) ||
        a.descripcion.toLowerCase().includes(filtro) ||
        a.codigo.toLowerCase().includes(filtro)
    );
    mostrarTablaArticulos(articulosFiltrados);
});

/**
 * Crear nuevo artículo
 */
document.getElementById("formNuevoArticulo")?.addEventListener("submit", async function (e) {
    e.preventDefault();

    const nuevoArticulo = {
        codigo_sum: document.getElementById("codigoSUM").value,
        codigo: document.getElementById("codigo").value,
        rubro: document.getElementById("rubro").value,
        clase: document.getElementById("clase").value,
        item: document.getElementById("item").value,
        descripcion: document.getElementById("descripcion").value,
        especificaciones_tecnicas: document.getElementById("especificaciones").value,
        presentacion: document.getElementById("presentacion").value
    };

    try {
        const resultado = await apiPost("/articulos/", nuevoArticulo);
        mostrarExito("Artículo creado correctamente");
        limpiarFormulario("formNuevoArticulo");
        document.querySelector("#modalNuevoArticulo .btn-close").click();
        cargarArticulos();
    } catch (error) {
        mostrarError("Error al crear artículo");
    }
});

/**
 * Editar artículo
 */
async function editarArticulo(id) {
    const articulo = articulosGlobal.find(a => a.id === id);
    if (!articulo) return;

    document.getElementById("codigoSUM").value = articulo.codigo_sum;
    document.getElementById("codigo").value = articulo.codigo;
    document.getElementById("rubro").value = articulo.rubro;
    document.getElementById("clase").value = articulo.clase;
    document.getElementById("item").value = articulo.item;
    document.getElementById("descripcion").value = articulo.descripcion;
    document.getElementById("especificaciones").value = articulo.especificaciones_tecnicas;
    document.getElementById("presentacion").value = articulo.presentacion;

    const modal = new bootstrap.Modal(document.getElementById("modalNuevoArticulo"));
    modal.show();

    // Cambiar el comportamiento del formulario
    const form = document.getElementById("formNuevoArticulo");
    form.onsubmit = async (e) => {
        e.preventDefault();
        
        const articuloActualizado = {
            codigo_sum: document.getElementById("codigoSUM").value,
            codigo: document.getElementById("codigo").value,
            rubro: document.getElementById("rubro").value,
            clase: document.getElementById("clase").value,
            item: document.getElementById("item").value,
            descripcion: document.getElementById("descripcion").value,
            especificaciones_tecnicas: document.getElementById("especificaciones").value,
            presentacion: document.getElementById("presentacion").value
        };

        try {
            await apiPut(`/articulos/${id}`, articuloActualizado);
            mostrarExito("Artículo actualizado correctamente");
            limpiarFormulario("formNuevoArticulo");
            document.querySelector("#modalNuevoArticulo .btn-close").click();
            cargarArticulos();
            // Restaurar el comportamiento original
            form.onsubmit = null;
        } catch (error) {
            mostrarError("Error al actualizar artículo");
        }
    };
}

/**
 * Eliminar artículo
 */
async function eliminarArticulo(id) {
    if (!confirmar("¿Estás seguro de que deseas eliminar este artículo?")) {
        return;
    }

    try {
        await apiDelete(`/articulos/${id}`);
        mostrarExito("Artículo eliminado correctamente");
        cargarArticulos();
    } catch (error) {
        mostrarError("Error al eliminar artículo");
    }
}

/**
 * Importar artículos desde Excel
 */
document.getElementById("formImportarExcel")?.addEventListener("submit", async function (e) {
    e.preventDefault();

    const archivo = document.getElementById("archivoExcel").files[0];
    if (!archivo) {
        mostrarError("Selecciona un archivo");
        return;
    }

    const formData = new FormData();
    formData.append("file", archivo);

    try {
        const resultado = await apiPostFormData("/articulos/importar-excel/", formData);
        mostrarExito(`${resultado.articulos_creados} artículos importados correctamente`);
        
        if (resultado.errores.length > 0) {
            mostrarInfo(`Errores: ${resultado.errores.join(", ")}`);
        }

        limpiarFormulario("formImportarExcel");
        document.querySelector("#modalImportarExcel .btn-close").click();
        
        // Pequeño retraso para que el modal se cierre antes de recargar
        setTimeout(() => {
            cargarArticulos();
        }, 500);
    } catch (error) {
        mostrarError("Error al importar archivo");
        console.error("Detalle del error:", error);
    }
});
