from fastapi import APIRouter, Request, HTTPException
from datetime import datetime
from typing import Optional
from modulos.reventa.acceso_datos.reventa_dao import ReventaDAOMySQL
from modulos.reventa.acceso_datos.reventa_dto import LoteDTO, EstadoLote

router = APIRouter()
dao = ReventaDAOMySQL()

class ReventaSubject:
    def __init__(self):
        self.observadores = []

    def agregar_observador(self, obs):
        self.observadores.append(obs)

    def notificar_lote_creado(self, lote: LoteDTO):
        for obs in self.observadores:
            obs.actualizar(lote, "lote_creado")

    def notificar_lote_eliminado(self, lote: LoteDTO):
        for obs in self.observadores:
            obs.actualizar(lote, "lote_eliminado")

class ReventaNotificador:
    def actualizar(self, data, evento: str):
        if evento == "lote_creado":
            print(f"Notificación: Lote creado - {data.nombre}")
        elif evento == "lote_eliminado":
            print(f"Notificación: Lote eliminado - {data.nombre}")

class AdminReventaNotificador:
    def actualizar(self, data, evento: str):
        if evento == "lote_creado":
            print(f"Admin Notificación: Lote creado - {data.nombre}")
        elif evento == "lote_eliminado":
            print(f"Admin Notificación: Lote eliminado - {data.nombre}")

sujeto = ReventaSubject()
sujeto.agregar_observador(ReventaNotificador())
sujeto.agregar_observador(AdminReventaNotificador())

@router.post("/lotes")
async def crear_lote(req: Request):
    try:
        data = await req.json()
        campos_requeridos = ["nombre", "descripcion", "cantidad_piezas", "precio_lote", "categoria", "revendedor_email"]
        if not all(campo in data for campo in campos_requeridos):
            raise HTTPException(status_code=400, detail="Faltan datos requeridos")

        lote = LoteDTO(
            nombre=data["nombre"],
            descripcion=data["descripcion"],
            cantidad_piezas=int(data["cantidad_piezas"]),
            precio_lote=float(data["precio_lote"]),
            categoria=data["categoria"],
            estado=EstadoLote.DISPONIBLE,
            fecha_creacion=datetime.now(),
            revendedor_email=data["revendedor_email"]
        )

        dao.guardar_lote(lote)
        sujeto.notificar_lote_creado(lote)

        return {"mensaje": "Lote creado correctamente", "lote_id": lote.id}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.get("/lotes")
async def listar_lotes():
    try:
        lotes = dao.obtener_todos_lotes()
        lista_lotes = []
        for lote in lotes:
            lista_lotes.append({
                "id": lote.id,
                "nombre": lote.nombre,
                "descripcion": lote.descripcion,
                "cantidad_piezas": lote.cantidad_piezas,
                "precio_lote": lote.precio_lote,
                "categoria": lote.categoria,
                "estado": lote.estado.value if hasattr(lote.estado, "value") else lote.estado,
                "fecha_creacion": lote.fecha_creacion.isoformat() if lote.fecha_creacion else None,
                "revendedor_email": lote.revendedor_email
            })
        return lista_lotes
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener lotes: {str(e)}")

@router.delete("/lotes/{lote_id}")
async def eliminar_lote(lote_id: int):
    try:
        lote = dao.obtener_lote_por_id(lote_id)
        if not lote:
            raise HTTPException(status_code=404, detail="Lote no encontrado")

        eliminado = dao.eliminar_lote(lote_id)
        if eliminado:
            sujeto.notificar_lote_eliminado(lote)
            return {"mensaje": "Lote eliminado correctamente"}
        else:
            raise HTTPException(status_code=400, detail="No se pudo eliminar el lote")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")
