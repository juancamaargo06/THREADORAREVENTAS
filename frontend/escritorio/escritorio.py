import tkinter as tk
from tkinter import ttk, messagebox
import requests
from datetime import datetime

API_BASE = "http://localhost:8000"

class SistemaReventaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📦 Módulo de Reventa")
        self.root.geometry("900x600")

        self.crear_pestana_reventa()
        self.cargar_lotes()  # Cargar al iniciar

    def crear_pestana_reventa(self):
        tab_control = ttk.Notebook(self.root)
        tab_control.pack(fill="both", expand=True, padx=10, pady=10)

        reventa_tab = ttk.Frame(tab_control)
        tab_control.add(reventa_tab, text="Reventa")

        # Botones de acciones
        acciones_frame = ttk.Frame(reventa_tab)
        acciones_frame.pack(fill="x", pady=10)

        ttk.Button(acciones_frame, text="Recargar Lotes", command=self.cargar_lotes).pack(side="left", padx=5)
        ttk.Button(acciones_frame, text="Agregar Lote", command=self.agregar_lote).pack(side="left", padx=5)
        ttk.Button(acciones_frame, text="Eliminar Lote", command=self.eliminar_lote).pack(side="left", padx=5)

        # Tabla
        columnas = ("ID", "Nombre", "Descripción", "Cantidad", "Precio", "Categoría", "Estado", "Fecha", "Revendedor")
        self.tree_lotes = ttk.Treeview(reventa_tab, columns=columnas, show="headings")
        for col in columnas:
            self.tree_lotes.heading(col, text=col)
            self.tree_lotes.column(col, width=100)
        self.tree_lotes.pack(fill="both", expand=True, padx=10, pady=10)

    def cargar_lotes(self):
        for item in self.tree_lotes.get_children():
            self.tree_lotes.delete(item)

        try:
            response = requests.get(f"{API_BASE}/lotes/")
            if response.status_code == 200:
                lotes = response.json()  # Lista directa
                for lote in lotes:
                    self.tree_lotes.insert("", "end", values=(
                        lote["id"],
                        lote["nombre"],
                        lote["descripcion"],
                        lote["cantidad_piezas"],
                        lote["precio_lote"],
                        lote["categoria"],
                        lote["estado"],
                        lote["fecha_creacion"],
                        lote["revendedor_email"]
                    ))
            else:
                messagebox.showerror("Error", f"No se pudieron cargar los lotes. Código: {response.status_code}")
        except requests.exceptions.ConnectionError:
            messagebox.showerror("Error de conexión", "No se pudo conectar al servidor.")

    def agregar_lote(self):
        win = tk.Toplevel(self.root)
        win.title("Agregar Lote")
        campos = ["Nombre", "Descripción", "Cantidad", "Precio", "Categoría", "Revendedor"]
        entradas = {}

        for i, campo in enumerate(campos):
            ttk.Label(win, text=campo).grid(row=i, column=0, padx=5, pady=5, sticky="e")
            entrada = ttk.Entry(win, width=30)
            entrada.grid(row=i, column=1, padx=5, pady=5)
            entradas[campo] = entrada

        def guardar():
            try:
                data = {
                    "nombre": entradas["Nombre"].get(),
                    "descripcion": entradas["Descripción"].get(),
                    "cantidad_piezas": int(entradas["Cantidad"].get()),
                    "precio_lote": float(entradas["Precio"].get()),
                    "categoria": entradas["Categoría"].get(),
                    "estado": "disponible",  # igual que consola
                    "fecha_creacion": datetime.now().isoformat(),
                    "revendedor_email": entradas["Revendedor"].get()
                }
            except ValueError:
                messagebox.showerror("Error", "Cantidad y Precio deben ser numéricos.")
                return

            try:
                response = requests.post(f"{API_BASE}/lotes/", json=data)
                if response.status_code in (200, 201):  # acepta ambas
                    messagebox.showinfo("Éxito", "Lote agregado correctamente.")
                    win.destroy()
                    self.cargar_lotes()
                else:
                    msg = response.json().get("detail", "No se pudo agregar el lote.")
                    messagebox.showerror("Error", msg)
            except requests.exceptions.ConnectionError:
                messagebox.showerror("Error de conexión", "No se pudo conectar al servidor.")

        ttk.Button(win, text="Guardar", command=guardar).grid(row=len(campos), column=0, columnspan=2, pady=10)

    def eliminar_lote(self):
        seleccionado = self.tree_lotes.focus()
        if not seleccionado:
            messagebox.showwarning("Atención", "Seleccione un lote para eliminar.")
            return

        lote_id = self.tree_lotes.item(seleccionado, "values")[0]
        if messagebox.askyesno("Confirmar", f"¿Eliminar lote ID {lote_id}?"):
            try:
                response = requests.delete(f"{API_BASE}/lotes/{lote_id}")
                if response.status_code == 200:
                    messagebox.showinfo("Éxito", "Lote eliminado.")
                    self.cargar_lotes()
                else:
                    messagebox.showerror("Error", f"No se pudo eliminar el lote. Código: {response.status_code}")
            except requests.exceptions.ConnectionError:
                messagebox.showerror("Error de conexión", "No se pudo conectar al servidor.")

if __name__ == "__main__":
    root = tk.Tk()
    app = SistemaReventaApp(root)
    root.mainloop()
