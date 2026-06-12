// ===== SECCIÓN 4: REPORTES =====

/**
 * Manejar cambio en selección de requerimiento
 */
document.getElementById("requerimientoReportes")?.addEventListener("change", async function () {
    const requerimientoId = this.value;
    const botonesReportes = document.getElementById("botonesReportes");
    const preview = document.getElementById("previewReportes");

    if (!requerimientoId) {
        botonesReportes.style.display = "none";
        preview.innerHTML = `<p class="text-muted">Selecciona un requerimiento para ver la previsualización</p>`;
        return;
    }

    botonesReportes.style.display = "flex";
    
    try {
        await cargarPreviewReporte(requerimientoId);
    } catch (error) {
        mostrarError("Error al cargar previsualización");
    }
});

/**
 * Cargar previsualización de reporte
 */
async function cargarPreviewReporte(requerimientoId) {
    try {
        const datos = await apiGet(`/reportes/${requerimientoId}`);
        mostrarPreviewDatos(datos);
    } catch (error) {
        console.error("Error:", error);
    }
}

/**
 * Mostrar previsualización de datos
 */
function mostrarPreviewDatos(datos) {
    const preview = document.getElementById("previewReportes");
    
    let totalGeneral = 0;
    
    const tablasHtml = `
        <div class="row mb-4">
            <div class="col-md-12">
                <h5><i class="fas fa-file-excel"></i> Previsualización de Datos</h5>
                
                <h6 class="mt-3">Requerimiento: ${datos.requerimiento.nombre}</h6>
                <p class="text-muted">${datos.requerimiento.descripcion || "Sin descripción"}</p>
                
                <h6 class="mt-4">Proveedores:</h6>
                <ul class="list-unstyled">
                    ${datos.proveedores.map(p => `<li><strong>${p.nombre}</strong> (CUIT: ${p.cuit})</li>`).join("")}
                </ul>
                
                <h6 class="mt-4">Artículos y Precios:</h6>
                <div class="table-responsive">
                    <table class="table table-sm table-striped">
                        <thead class="table-dark">
                            <tr>
                                <th>Código</th>
                                <th>Descripción</th>
                                <th>Cantidad</th>
                                ${datos.proveedores.map(p => `<th>${p.nombre}</th>`).join("")}
                                <th>Promedio</th>
                                <th>Total</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${datos.detalles.map(detalle => {
                                let subtotal = detalle.precio_total_promedio;
                                totalGeneral += subtotal;
                                return `
                                    <tr>
                                        <td>${detalle.articulo.codigo_sum}</td>
                                        <td><small>${detalle.articulo.descripcion}</small></td>
                                        <td>${detalle.cantidad}</td>
                                        ${detalle.precios.map(p => `<td>${p.precio_unitario ? formatoMoneda(p.precio_unitario) : "-"}</td>`).join("")}
                                        <td><strong>${formatoMoneda(detalle.precio_promedio)}</strong></td>
                                        <td><strong>${formatoMoneda(detalle.precio_total_promedio)}</strong></td>
                                    </tr>
                                `;
                            }).join("")}
                            <tr class="table-warning">
                                <td colspan="${3 + datos.proveedores.length}" class="text-end"><strong>TOTAL:</strong></td>
                                <td colspan="2"><strong>${formatoMoneda(totalGeneral)}</strong></td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    `;
    
    preview.innerHTML = tablasHtml;
}

/**
 * Descargar Planilla Total
 */
document.getElementById("btnDescargarPlanillaTotales")?.addEventListener("click", function () {
    const requerimientoId = document.getElementById("requerimientoReportes").value;
    
    if (!requerimientoId) {
        mostrarError("Selecciona un requerimiento");
        return;
    }

    descargarArchivo(`/reportes/generar-planilla-total/${requerimientoId}`, `planilla_total_${requerimientoId}.xlsx`);
});

/**
 * Descargar Requerimiento
 */
document.getElementById("btnDescargarRequerimiento")?.addEventListener("click", function () {
    const requerimientoId = document.getElementById("requerimientoReportes").value;
    
    if (!requerimientoId) {
        mostrarError("Selecciona un requerimiento");
        return;
    }

    descargarArchivo(`/reportes/generar-requerimiento/${requerimientoId}`, `requerimiento_${requerimientoId}.xlsx`);
});

/**
 * Descargar Detalles Técnicos
 */
document.getElementById("btnDescargarDetallesTecnicos")?.addEventListener("click", function () {
    const requerimientoId = document.getElementById("requerimientoReportes").value;
    
    if (!requerimientoId) {
        mostrarError("Selecciona un requerimiento");
        return;
    }

    descargarArchivo(`/reportes/generar-detalles-tecnicos/${requerimientoId}`, `detalles_tecnicos_${requerimientoId}.xlsx`);
});

/**
 * Generar Nota de Solicitud (PDF)
 */
document.getElementById("btnGenerarNotaSolicitud")?.addEventListener("click", function () {
    const requerimientoId = document.getElementById("requerimientoReportes").value;
    
    if (!requerimientoId) {
        mostrarError("Selecciona un requerimiento");
        return;
    }

    descargarArchivo(`/reportes/generar-nota-solicitud/${requerimientoId}`, `nota_solicitud_${requerimientoId}.pdf`);
});

/**
 * Función auxiliar para formatear moneda (ya está en app.js, pero se reitera)
 */
function formatoMoneda(valor) {
    return new Intl.NumberFormat('es-AR', {
        style: 'currency',
        currency: 'ARS'
    }).format(valor);
}
