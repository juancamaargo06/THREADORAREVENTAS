document.addEventListener("DOMContentLoaded", () => {
    const btnListarLotes = document.getElementById("btn-listar-lotes");
    const btnMostrarCrearLote = document.getElementById("btnMostrarCrearLote");

    if (btnListarLotes) {
        btnListarLotes.addEventListener("click", listarLotes);
    }

    if (btnMostrarCrearLote) {
        btnMostrarCrearLote.addEventListener("click", mostrarCrearLote);
    }
});

function mostrarCrearLote() {
    const form = document.getElementById("formCrearLote");
    if (form) {
        form.style.display = "block";
    }
}

async function listarLotes() {
    try {
        const res = await fetch(API_BASE + ENDPOINTS.lotes);
        if (!res.ok) throw new Error("Error al cargar lotes");

        const data = await res.json();
        const lotes = Array.isArray(data) ? data : data.lotes || [];

        const tabla = document.getElementById("tablaLotes");
        if (!tabla) {
            console.error("No se encontró el elemento con id 'tablaLotes'");
            return;
        }

        tabla.innerHTML = lotes.map(lote => `
            <tr>
                <td><input type="radio" name="loteSeleccionado" value="${lote.id}"></td>
                <td>${lote.id}</td>
                <td>${lote.nombre}</td>
                <td>${lote.descripcion}</td>
                <td>${lote.cantidad_piezas}</td>
                <td>$${Number(lote.precio_lote).toFixed(2)}</td>
                <td>${lote.categoria}</td>
                <td>${lote.estado}</td>
                <td>${lote.fecha_creacion ? new Date(lote.fecha_creacion).toLocaleDateString() : ""}</td>
                <td>${lote.revendedor_email}</td>
            </tr>
        `).join('');
    } catch (error) {
        console.error("Error al listar lotes:", error);
        alert("Hubo un error al listar los lotes.");
    }
}


document.addEventListener("DOMContentLoaded", () => {
    const btnMostrarCrearLote = document.getElementById("btnMostrarCrearLote");
    const formLote = document.getElementById("formLote");

    if (btnMostrarCrearLote) {
        btnMostrarCrearLote.addEventListener("click", mostrarCrearLote);
    }

    if (formLote) {
        formLote.addEventListener("submit", crearLote);
    }
});

function mostrarCrearLote() {
    const form = document.getElementById("formCrearLote");
    if (form) {
        form.style.display = "block";
    }
}


async function crearLote(event) {
    event.preventDefault();

    const body = {
        nombre: document.getElementById("nombreLote").value.trim(),
        descripcion: document.getElementById("descripcionLote").value.trim(),
        cantidad_piezas: parseInt(document.getElementById("cantidadPiezas").value),
        precio_lote: parseFloat(document.getElementById("precioLote").value),
        categoria: document.getElementById("categoriaLote").value.trim(),
        revendedor_email: document.getElementById("revendedorEmail").value.trim(),
    };

    try {
        const res = await fetch(API_BASE + ENDPOINTS.lotes, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(body),
        });

        if (res.ok) {
            alert("Lote creado correctamente");
            cancelarCrearLote();
        } else {
            const errorData = await res.json();
            alert(errorData.detail || "Error al crear lote");
        }
    } catch (error) {
        alert("Error en la conexión: " + error.message);
    }
}


document.addEventListener("DOMContentLoaded", () => {
  const btnEliminar = document.getElementById("btnEliminarLote");
  const tablaLotes = document.getElementById("tablaLotes");

  // Habilitar botón eliminar solo si hay lote seleccionado
  tablaLotes.addEventListener("change", (e) => {
    if (e.target.name === "loteSeleccionado") {
      btnEliminar.disabled = !e.target.checked;
    }
  });

  btnEliminar.addEventListener("click", eliminarLoteSeleccionado);

  listarLotes(); // cargar lotes al inicio
});

async function eliminarLoteSeleccionado(event) {
    event.preventDefault();

    const loteSeleccionado = document.querySelector('input[name="loteSeleccionado"]:checked');
    if (!loteSeleccionado) {
        alert("Por favor selecciona un lote para eliminar.");
        return;
    }

    const id = loteSeleccionado.value;
    if (!confirm(`¿Seguro que quieres eliminar el lote con ID ${id}?`)) return;

    const url = API_BASE + ENDPOINTS.lote_by_id(id);

    try {
        const res = await fetch(url, { method: "DELETE" });

        if (res.ok) {
            alert("Lote eliminado correctamente");
            listarLotes(); // recarga lista de lotes
        } else {
            const errorData = await res.json();
            alert(errorData.detail || "Error al eliminar lote");
        }
    } catch (error) {
        alert("Error en la conexión: " + error.message);
    }
}



// Eventos cuando cargue la página
document.addEventListener("DOMContentLoaded", () => {
    document.getElementById("btnCargarLotes").addEventListener("click", listarLotes);
    document.getElementById("btnMostrarCrearLote").addEventListener("click", mostrarCrearLote);
    document.getElementById("formLote").addEventListener("submit", crearLote);
    document.getElementById("btnEliminarLote").addEventListener("click", eliminarLoteSeleccionado);
    listarLotes();  // carga inicial
});
