// ===== SECCIÓN 2: REQUERIMIENTOS =====

let requerimientos = [];
let articulosSeleccionadosTemp = [];

/**
 * Cargar requerimientos
 */
async function cargarRequerimientos() {
    try {
        requerimientos = await apiGet("/requerimientos/");
        mostrarListaRequerimientos();
        cargarRequerimientosSelect();
    } catch (error) {
        console.error("Error al cargar requerimientos:", error);
    }
}

/**
 * Mostrar lista de requerimientos
 */
function mostrarListaRequerimientos() {
    const lista = document.getElementById("listaRequerimientos");
    lista.innerHTML = "";

    if (requerimientos.length === 0) {
        lista.innerHTML = `<p class="text-muted">No hay requerimientos creados</p>`;
        return;
    }

    requerimientos.forEach(req => {
        const item = document.createElement("div");
        item.className = "list-group-item";
        item.innerHTML = `
            <div class="d-flex justify-content-between align-items-start">
                <div>
                    <h6 class="mb-1"><i class="fas fa-clipboard"></i> ${req.nombre}</h6>
                    <p class="mb-1 small text-muted">${req.descripcion || "Sin descripción"}</p>
                    <span class="badge badge-info">${req.cantidad_articulos} artículos</span>
                    <span class="badge badge-success ms-1">${req.estado}</span>
                </div>
                <div>
                    <button class="btn btn-sm btn-warning" onclick="verDetalleRequerimiento(${req.id})" title="Ver">
                        <i class="fas fa-eye"></i>
                    </button>
                    <button class="btn btn-sm btn-danger" onclick="eliminarRequerimiento(${req.id})" title="Eliminar">
                        <i class="fas fa-trash"></i>
                    </button>
                </div>
            </div>
        `;
        lista.appendChild(item);
    });
}

/**
 * Cargar requerimientos en selects
 */
function cargarRequerimientosSelect() {
    const select1 = document.getElementById("requerimientoSeleccionado");
    const select2 = document.getElementById("requerimientoReportes");
    
    if (select1) {
        select1.innerHTML = `<option value="">-- Seleccionar requerimiento --</option>`;
        requerimientos.forEach(req => {
            const option = document.createElement("option");
            option.value = req.id;
            option.textContent = `${req.nombre} (${req.cantidad_articulos} artículos)`;
            select1.appendChild(option);
        });
    }
    
    if (select2) {
        select2.innerHTML = `<option value="">-- Seleccionar requerimiento --</option>`;
        requerimientos.forEach(req => {
            const option = document.createElement("option");
            option.value = req.id;
            option.textContent = `${req.nombre} (${req.cantidad_articulos} artículos)`;
            select2.appendChild(option);
        });
    }
}

/**
 * Agregar campo de artículo al formulario
 */
document.getElementById("btnAgregarArticulo")?.addEventListener("click", function () {
    const selectores = document.getElementById("selectoresArticulos");
    const id = Date.now();
    
    const div = document.createElement("div");
    div.id = `selector-${id}`;
    div.className = "mb-3";
    div.innerHTML = `
        <div class="input-group">
            <select class="form-select articulo-selector" data-id="${id}" required>
                <option value="">-- Seleccionar artículo --</option>
                ${articulosGlobal.map(a => `<option value="${a.id}">${a.codigo_sum} - ${a.descripcion}</option>`).join("")}
            </select>
            <input type="number" class="form-control cantidad-selector" data-id="${id}" placeholder="Cantidad" step="0.01" min="0" required>
            <button type="button" class="btn btn-danger" onclick="document.getElementById('selector-${id}').remove()">
                <i class="fas fa-times"></i>
            </button>
        </div>
    `;
    
    selectores.appendChild(div);
});

/**
 * Crear requerimiento
 */
document.getElementById("formNuevoRequerimiento")?.addEventListener("submit", async function (e) {
    e.preventDefault();

    const nombre = document.getElementById("nombreRequerimiento").value;
    const descripcion = document.getElementById("descripcionRequerimiento").value;
    
    // Recopilar artículos seleccionados
    const articulos = [];
    document.querySelectorAll(".articulo-selector").forEach(select => {
        const id = select.getAttribute("data-id");
        const articulo_id = select.value;
        const cantidad = document.querySelector(`.cantidad-selector[data-id="${id}"]`).value;
        
        if (articulo_id && cantidad) {
            articulos.push({
                articulo_id: parseInt(articulo_id),
                cantidad: parseFloat(cantidad)
            });
        }
    });

    if (articulos.length === 0) {
        mostrarError("Debes seleccionar al menos un artículo");
        return;
    }

    try {
        const resultado = await apiPost("/requerimientos/", {
            nombre,
            descripcion,
            articulos
        });

        mostrarExito("Requerimiento creado correctamente");
        limpiarFormulario("formNuevoRequerimiento");
        document.getElementById("selectoresArticulos").innerHTML = "";
        cargarRequerimientos();
    } catch (error) {
        mostrarError("Error al crear requerimiento");
    }
});

/**
 * Ver detalle de requerimiento
 */
async function verDetalleRequerimiento(id) {
    try {
        const req = await apiGet(`/requerimientos/${id}`);
        
        const detalleHtml = `
            <div class="alert alert-info">
                <h5>${req.nombre}</h5>
                <p>${req.descripcion || "Sin descripción"}</p>
                <strong>Artículos:</strong>
                <table class="table table-sm mt-2">
                    <thead>
                        <tr>
                            <th>Código</th>
                            <th>Descripción</th>
                            <th>Cantidad</th>
                        </tr>
                    </thead>
                    <tbody>
                        ${req.detalles.map(d => `
                            <tr>
                                <td>${d.articulo.codigo_sum}</td>
                                <td>${d.articulo.descripcion}</td>
                                <td>${d.cantidad}</td>
                            </tr>
                        `).join("")}
                    </tbody>
                </table>
            </div>
        `;
        
        alert(detalleHtml);
    } catch (error) {
        mostrarError("Error al obtener detalles");
    }
}

/**
 * Eliminar requerimiento
 */
async function eliminarRequerimiento(id) {
    if (!confirmar("¿Estás seguro de que deseas eliminar este requerimiento?")) {
        return;
    }

    try {
        await apiDelete(`/requerimientos/${id}`);
        mostrarExito("Requerimiento eliminado correctamente");
        cargarRequerimientos();
    } catch (error) {
        mostrarError("Error al eliminar requerimiento");
    }
}
