// ===== SECCIÓN 3: PROVEEDORES =====

let proveedoresActuales = [];
let articulosRequerimientoActual = [];

/**
 * Cargar opciones de proveedores en select
 */
async function cargarProveedoresSelect() {
    try {
        const requerimientos = await apiGet("/requerimientos/");
        // Esta función se usa para actualizar los selects
    } catch (error) {
        console.error("Error al cargar proveedores:", error);
    }
}

/**
 * Cargar proveedores de un requerimiento
 */
document.getElementById("btnCargarProveedores")?.addEventListener("click", async function () {
    const requerimientoId = document.getElementById("requerimientoSeleccionado").value;
    
    if (!requerimientoId) {
        mostrarError("Selecciona un requerimiento");
        return;
    }

    try {
        // Cargar proveedores
        const proveedores = await apiGet(`/proveedores/requerimiento/${requerimientoId}`);
        proveedoresActuales = proveedores;
        mostrarListaProveedoresRequerimiento(proveedores);
        
        // Cargar artículos del requerimiento
        const req = await apiGet(`/requerimientos/${requerimientoId}`);
        articulosRequerimientoActual = req.detalles;
        
        // Actualizar select de proveedores
        const selectProveedor = document.getElementById("proveedorSeleccionado");
        selectProveedor.innerHTML = `<option value="">-- Seleccionar proveedor --</option>`;
        proveedores.forEach(p => {
            const option = document.createElement("option");
            option.value = p.id;
            option.textContent = `${p.nombre} (CUIT: ${p.cuit})`;
            selectProveedor.appendChild(option);
        });
        
        mostrarExito("Proveedores cargados");
    } catch (error) {
        mostrarError("Error al cargar proveedores");
    }
});

/**
 * Mostrar lista de proveedores del requerimiento
 */
function mostrarListaProveedoresRequerimiento(proveedores) {
    const lista = document.getElementById("listaProveedoresRequerimiento");
    lista.innerHTML = "";

    if (proveedores.length === 0) {
        lista.innerHTML = `<p class="text-muted">No hay proveedores para este requerimiento</p>`;
        return;
    }

    proveedores.forEach(prov => {
        const item = document.createElement("div");
        item.className = "list-group-item";
        item.innerHTML = `
            <div class="d-flex justify-content-between align-items-start">
                <div>
                    <h6 class="mb-1"><i class="fas fa-industry"></i> ${prov.nombre}</h6>
                    <p class="mb-0 small text-muted">CUIT: ${prov.cuit}</p>
                </div>
                <button class="btn btn-sm btn-danger" onclick="eliminarProveedor(${prov.id})">
                    <i class="fas fa-trash"></i>
                </button>
            </div>
        `;
        lista.appendChild(item);
    });
}

/**
 * Crear nuevo proveedor
 */
document.getElementById("formNuevoProveedor")?.addEventListener("submit", async function (e) {
    e.preventDefault();

    const requerimientoId = document.getElementById("requerimientoSeleccionado").value;
    
    if (!requerimientoId) {
        mostrarError("Selecciona un requerimiento primero");
        return;
    }

    const nuevoProveedor = {
        requerimiento_id: parseInt(requerimientoId),
        nombre: document.getElementById("nombreProveedor").value,
        cuit: document.getElementById("cuitProveedor").value
    };

    try {
        const resultado = await apiPost("/proveedores/", nuevoProveedor);
        mostrarExito("Proveedor creado correctamente");
        limpiarFormulario("formNuevoProveedor");
        
        // Recargar proveedores
        const proveedores = await apiGet(`/proveedores/requerimiento/${requerimientoId}`);
        proveedoresActuales = proveedores;
        mostrarListaProveedoresRequerimiento(proveedores);
        
        // Actualizar select
        const selectProveedor = document.getElementById("proveedorSeleccionado");
        selectProveedor.innerHTML = `<option value="">-- Seleccionar proveedor --</option>`;
        proveedores.forEach(p => {
            const option = document.createElement("option");
            option.value = p.id;
            option.textContent = `${p.nombre} (CUIT: ${p.cuit})`;
            selectProveedor.appendChild(option);
        });
    } catch (error) {
        mostrarError("Error al crear proveedor");
    }
});

/**
 * Eliminar proveedor
 */
async function eliminarProveedor(id) {
    if (!confirmar("¿Estás seguro de que deseas eliminar este proveedor?")) {
        return;
    }

    try {
        await apiDelete(`/proveedores/${id}`);
        mostrarExito("Proveedor eliminado");
        
        const requerimientoId = document.getElementById("requerimientoSeleccionado").value;
        if (requerimientoId) {
            const proveedores = await apiGet(`/proveedores/requerimiento/${requerimientoId}`);
            proveedoresActuales = proveedores;
            mostrarListaProveedoresRequerimiento(proveedores);
        }
    } catch (error) {
        mostrarError("Error al eliminar proveedor");
    }
}

/**
 * Cargar precios al seleccionar proveedor
 */
document.getElementById("proveedorSeleccionado")?.addEventListener("change", async function () {
    const proveedorId = this.value;
    
    if (!proveedorId) {
        document.getElementById("cuerpoTablaPrecios").innerHTML = "";
        return;
    }

    try {
        const precios = await apiGet(`/proveedores/${proveedorId}/precios-completos`);
        mostrarTablaPrecios(precios, proveedorId);
    } catch (error) {
        mostrarError("Error al cargar precios");
    }
});

/**
 * Mostrar tabla de precios
 */
function mostrarTablaPrecios(precios, proveedorId) {
    const tbody = document.getElementById("cuerpoTablaPrecios");
    tbody.innerHTML = "";

    if (articulosRequerimientoActual.length === 0) {
        tbody.innerHTML = `<tr><td colspan="5" class="text-center text-muted">No hay artículos en este requerimiento</td></tr>`;
        return;
    }

    articulosRequerimientoActual.forEach(detalle => {
        const precio = precios.find(p => p.articulo_id === detalle.articulo.id);
        const fila = document.createElement("tr");
        
        fila.innerHTML = `
            <td>${detalle.articulo.codigo_sum}</td>
            <td>${detalle.articulo.descripcion}</td>
            <td><small>${detalle.articulo.especificaciones_tecnicas}</small></td>
            <td>
                <input type="number" class="form-control form-control-sm precio-input" 
                    data-proveedor="${proveedorId}" 
                    data-articulo="${detalle.articulo.id}"
                    step="0.01" min="0" 
                    value="${precio ? precio.precio_unitario : ''}"
                    placeholder="Ingresa precio">
            </td>
            <td>
                <button class="btn btn-sm btn-primary" 
                    onclick="guardarPrecio(${proveedorId}, ${detalle.articulo.id})">
                    <i class="fas fa-save"></i> Guardar
                </button>
            </td>
        `;
        tbody.appendChild(fila);
    });
}

/**
 * Guardar precio
 */
async function guardarPrecio(proveedorId, articuloId) {
    const input = document.querySelector(
        `.precio-input[data-proveedor="${proveedorId}"][data-articulo="${articuloId}"]`
    );
    const precio = input.value;

    if (!precio || parseFloat(precio) <= 0) {
        mostrarError("Ingresa un precio válido");
        return;
    }

    try {
        const resultado = await apiPost(`/proveedores/${proveedorId}/agregar-precio`, {
            articulo_id: articuloId,
            precio_unitario: parseFloat(precio)
        });

        mostrarExito("Precio guardado");
        input.style.backgroundColor = "#d4edda";
        setTimeout(() => {
            input.style.backgroundColor = "";
        }, 2000);
    } catch (error) {
        mostrarError("Error al guardar precio");
    }
}

/**
 * Guardar todos los precios del proveedor actual
 */
function guardarTodosLosPreciosActual() {
    const proveedorId = document.getElementById("proveedorSeleccionado").value;
    
    if (!proveedorId) {
        mostrarError("Selecciona un proveedor");
        return;
    }

    const inputs = document.querySelectorAll(`.precio-input[data-proveedor="${proveedorId}"]`);
    let guardados = 0;

    inputs.forEach(input => {
        const articuloId = input.getAttribute("data-articulo");
        const precio = input.value;

        if (precio && parseFloat(precio) > 0) {
            apiPost(`/proveedores/${proveedorId}/agregar-precio`, {
                articulo_id: parseInt(articuloId),
                precio_unitario: parseFloat(precio)
            }).then(() => {
                guardados++;
                input.style.backgroundColor = "#d4edda";
            }).catch(error => {
                console.error("Error al guardar:", error);
            });
        }
    });

    if (guardados > 0) {
        mostrarExito(`${guardados} precios guardados`);
    }
}
