from abc import ABC, abstractmethod
from modulos.reventa.acceso_datos.reventa_dto import (
    LoteDTO, InventarioRevendedorDTO, PedidoRevendedorDTO, VentaRevendedorDTO
)
import logging

logging.basicConfig(
    filename='modulos/reventa/logs/notificaciones.log',
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

class Observador(ABC, object):
    @abstractmethod
    def actualizar(self, data, evento: str):
        pass

class ReventaNotificador(Observador):
    def __init__(self, mostrar_por_pantalla: bool = True):
        self.mostrar_por_pantalla = mostrar_por_pantalla

    def _print(self, mensaje: str):
        if self.mostrar_por_pantalla:
            print(mensaje)

    def actualizar(self, data, evento: str):
        if evento == "lote_creado":
            logging.info(f"Nuevo lote creado - {getattr(data, 'nombre', '')}")
            self._print(f"Nuevo lote '{getattr(data, 'nombre', '')}' creado")
        elif evento == "lote_actualizado":
            logging.info(f"Lote actualizado - {getattr(data, 'nombre', '')}")
            self._print(f"Lote '{getattr(data, 'nombre', '')}' actualizado")
        elif evento == "lote_eliminado":
            logging.info(f"Lote eliminado - {getattr(data, 'nombre', '')}")
            self._print(f"Lote '{getattr(data, 'nombre', '')}' eliminado")
        elif evento == "inventario_agregado":
            logging.info(f"Inventario agregado - Lote ID: {getattr(data, 'lote_id', '')}")
            self._print("Item agregado al inventario")
        elif evento == "inventario_actualizado":
            logging.info(f"Inventario actualizado - ID: {getattr(data, 'id', '')}")
            self._print("Inventario actualizado")
        elif evento == "pedido_creado":
            logging.info(f"Nuevo pedido creado - ID: {getattr(data, 'id', '')}")
            self._print(f"Nuevo pedido #{getattr(data, 'id', '')} creado")
        elif evento == "estado_pedido_cambiado":
            logging.info(f"Estado de pedido cambiado - {data}")
            self._print(f"Estado de pedido actualizado a {data}")
        elif evento == "venta_registrada":
            logging.info(f"Venta registrada - ID: {getattr(data, 'id', '')}")
            self._print(f"Venta #{getattr(data, 'id', '')} registrada")
        else:
            logging.warning(f"Evento desconocido '{evento}' recibido en ReventaNotificador")
            self._print(f"Evento desconocido '{evento}'")

class AdminReventaNotificador(Observador):
    def __init__(self, mostrar_por_pantalla: bool = True):
        self.mostrar_por_pantalla = mostrar_por_pantalla

    def _print(self, mensaje: str):
        if self.mostrar_por_pantalla:
            print(mensaje)

    def actualizar(self, data, evento: str):
        if evento == "lote_creado":
            logging.info(f"ADMIN: Nuevo lote - {getattr(data, 'nombre', '')} - Precio: ${getattr(data, 'precio_lote', 0)}")
            self._print(f"ADMIN: Nuevo lote '{getattr(data, 'nombre', '')}' - ${getattr(data, 'precio_lote', 0)}")
        elif evento == "lote_actualizado":
            logging.info(f"ADMIN: Lote actualizado - {getattr(data, 'nombre', '')} - Estado: {getattr(data, 'estado', '')}")
            self._print(f"ADMIN: Lote '{getattr(data, 'nombre', '')}' actualizado - Estado: {getattr(data, 'estado', '')}")
        elif evento == "lote_eliminado":
            logging.info(f"ADMIN: Lote eliminado - {getattr(data, 'nombre', '')}")
            self._print(f"ADMIN: Lote '{getattr(data, 'nombre', '')}' eliminado")
        elif evento == "inventario_agregado":
            logging.info("ADMIN: Inventario agregado")
            self._print("ADMIN: Inventario agregado")
        elif evento == "inventario_actualizado":
            logging.info("ADMIN: Inventario actualizado")
            self._print("ADMIN: Inventario actualizado")
        elif evento == "pedido_creado":
            logging.info(f"ADMIN: Nuevo pedido - ${getattr(data, 'precio_total', 0)}")
            self._print(f"ADMIN: Nuevo pedido - ${getattr(data, 'precio_total', 0)}")
        elif evento == "estado_pedido_cambiado":
            logging.info(f"ADMIN: Estado de pedido cambiado - {data}")
            self._print(f"ADMIN: Estado de pedido actualizado - {data}")
        elif evento == "venta_registrada":
            logging.info(f"ADMIN: Venta registrada - ID: {getattr(data, 'id', '')}")
            self._print(f"ADMIN: Venta #{getattr(data, 'id', '')} registrada")
        else:
            logging.warning(f"ADMIN: Evento desconocido '{evento}' recibido")
            self._print(f"ADMIN: Evento desconocido '{evento}'")
