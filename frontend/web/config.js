// Configuración base de la API
const API_BASE = "http://localhost:8000";

// Endpoints para reventa (sin repetir API_BASE al llamar, solo path)
const ENDPOINTS = {
    lotes: "/lotes",
    lote_by_id: (id) => `/lotes/${id}`,
    crear_lote: "/lotes",
    actualizar_lote: (id) => `/lotes/${id}`,
    eliminar_lote: (id) => `/lotes/${id}`
};
