import requests
from datetime import datetime

API_BASE = "http://localhost:8000"

def listar_lotes():
    print("\nLISTA DE LOTES")
    try:
        response = requests.get(f"{API_BASE}/lotes/")
        print(f"Status code: {response.status_code}")
        print(f"Respuesta: {response.text}")  # Para debug visual del cuerpo
        if response.status_code == 200:
            lotes = response.json()
            for l in lotes:
                print(f"ID: {l['id']} | {l['nombre']} | {l['descripcion']} | Cant: {l['cantidad_piezas']} | Precio lote: {l['precio_lote']} | {l['categoria']} | Estado: {l['estado']} | Revendedor: {l['revendedor_email']}")
        else:
            print("Error al obtener lotes")
    except Exception as e:
        print(f"Error de conexión: {e}")
    input("\nPresione Enter para continuar...")

def agregar_lote():
    print("\nAGREGAR LOTE")
    nombre = input("Nombre: ")
    descripcion = input("Descripción: ")
    cantidad = int(input("Cantidad piezas: "))
    precio = float(input("Precio lote: "))
    categoria = input("Categoría: ")
    revendedor_email = input("Email del revendedor: ")

    data = {
        "nombre": nombre,
        "descripcion": descripcion,
        "cantidad_piezas": cantidad,
        "precio_lote": precio,
        "categoria": categoria,
        "estado": "disponible",
        "fecha_creacion": datetime.now().isoformat(),
        "revendedor_email": revendedor_email,
    }

    try:
        response = requests.post(f"{API_BASE}/lotes/", json=data)
        if response.status_code in (200, 201):
            print("Lote agregado correctamente")
        else:
            print(f"Error: {response.json().get('detail', 'No se pudo agregar')}")
    except Exception as e:
        print(f"Error de conexión: {e}")
    input("\nPresione Enter para continuar...")

def eliminar_lote():
    print("\nELIMINAR LOTE")
    lote_id = input("ID del lote: ")
    try:
        response = requests.delete(f"{API_BASE}/lotes/{lote_id}")
        if response.status_code == 200:
            print("Lote eliminado")
        else:
            print("No se pudo eliminar")
    except Exception as e:
        print(f"Error de conexión: {e}")
    input("\nPresione Enter para continuar...")

def menu_reventa():
    while True:
        print("\n" + "="*50)
        print("SISTEMA DE REVENTA")
        print("="*50)
        print("1. Listar lotes")
        print("2. Agregar lote")
        print("3. Eliminar lote")
        print("4. Salir")
        opcion = input("Seleccione: ")

        if opcion == "1":
            listar_lotes()
        elif opcion == "2":
            agregar_lote()
        elif opcion == "3":
            eliminar_lote()
        elif opcion == "4":
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    menu_reventa()
    print("Hasta luego")
