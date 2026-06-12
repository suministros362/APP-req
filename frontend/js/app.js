// ===== CONFIGURACIÓN GENERAL =====

const API_BASE_URL = "http://localhost:8000/api";

// Configurar Toastr
toastr.options = {
    "closeButton": true,
    "debug": false,
    "newestOnTop": true,
    "progressBar": true,
    "positionClass": "toast-top-right",
    "preventDuplicates": false,
    "onclick": null,
    "showDuration": "300",
    "hideDuration": "1000",
    "timeOut": "5000",
    "extendedTimeOut": "1000",
    "showEasing": "swing",
    "hideEasing": "linear",
    "showMethod": "fadeIn",
    "hideMethod": "fadeOut"
};

// ===== FUNCIONES UTILITARIAS =====

/**
 * Realizar petición GET
 */
async function apiGet(endpoint) {
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error("Error en GET:", error);
        toastr.error("Error al obtener datos");
        throw error;
    }
}

/**
 * Realizar petición POST
 */
async function apiPost(endpoint, data) {
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error("Error en POST:", error);
        toastr.error("Error al enviar datos");
        throw error;
    }
}

/**
 * Realizar petición PUT
 */
async function apiPut(endpoint, data) {
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error("Error en PUT:", error);
        toastr.error("Error al actualizar datos");
        throw error;
    }
}

/**
 * Realizar petición DELETE
 */
async function apiDelete(endpoint) {
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            method: "DELETE"
        });
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error("Error en DELETE:", error);
        toastr.error("Error al eliminar datos");
        throw error;
    }
}

/**
 * Realizar petición POST con FormData (para archivos)
 */
async function apiPostFormData(endpoint, formData) {
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            method: "POST",
            body: formData
        });
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error("Error en POST FormData:", error);
        toastr.error("Error al procesar archivo");
        throw error;
    }
}

/**
 * Descargar archivo
 */
async function descargarArchivo(endpoint, nombreArchivo) {
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = nombreArchivo;
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);
        document.body.removeChild(a);
        toastr.success("Archivo descargado correctamente");
    } catch (error) {
        console.error("Error al descargar archivo:", error);
        toastr.error("Error al descargar archivo");
    }
}

/**
 * Mostrar notificación de éxito
 */
function mostrarExito(mensaje) {
    toastr.success(mensaje, "¡Éxito!");
}

/**
 * Mostrar notificación de error
 */
function mostrarError(mensaje) {
    toastr.error(mensaje, "Error");
}

/**
 * Mostrar notificación de información
 */
function mostrarInfo(mensaje) {
    toastr.info(mensaje, "Información");
}

/**
 * Mostrar confirmación
 */
function confirmar(mensaje) {
    return confirm(mensaje);
}

/**
 * Formatear número como moneda
 */
function formatoMoneda(valor) {
    return new Intl.NumberFormat('es-AR', {
        style: 'currency',
        currency: 'ARS'
    }).format(valor);
}

/**
 * Formatear número decimal
 */
function formatoDecimal(valor, decimales = 2) {
    return Number(valor).toFixed(decimales);
}

/**
 * Limpiar formulario
 */
function limpiarFormulario(formId) {
    const form = document.getElementById(formId);
    if (form) {
        form.reset();
    }
}

// ===== EVENT LISTENERS GLOBALES =====

document.addEventListener("DOMContentLoaded", function () {
    console.log("Aplicación cargada");
    
    // Inicializar todas las secciones
    cargarArticulos();
    cargarRequerimientos();
    cargarProveedoresSelect();
});
