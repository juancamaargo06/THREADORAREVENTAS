from datetime import datetime
from enum import Enum

class EstadoLote(Enum):
    DISPONIBLE = "disponible"
    RESERVADO = "reservado"
    VENDIDO = "vendido"
    AGOTADO = "agotado"

class EstadoPedido(Enum):
    PENDIENTE = "pendiente"
    CONFIRMADO = "confirmado"
    EN_PROCESO = "en_proceso"
    ENVIADO = "enviado"
    ENTREGADO = "entregado"
    CANCELADO = "cancelado"

class LoteDTO:
    def __init__(self, id=None, nombre="", descripcion="", categoria="", 
                 cantidad_piezas=0, precio_lote=0.0, estado=EstadoLote.DISPONIBLE, 
                 fecha_creacion=None, fecha_actualizacion=None, imagen_url="",
                 condiciones="", ubicacion="", revendedor_email=""):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.categoria = categoria
        self.cantidad_piezas = cantidad_piezas
        self.precio_lote = precio_lote
        self.estado = estado
        self.fecha_creacion = fecha_creacion or datetime.now()
        self.fecha_actualizacion = fecha_actualizacion
        self.imagen_url = imagen_url
        self.condiciones = condiciones
        self.ubicacion = ubicacion
        self.revendedor_email = revendedor_email

    def __str__(self):
        return f"LoteDTO(id={self.id}, nombre='{self.nombre}', cantidad_piezas={self.cantidad_piezas}, estado={self.estado.value})"

class InventarioRevendedorDTO:
    def __init__(self, id=None, lote_id=None, 
                 cantidad_disponible=0, precio_venta=0.0, fecha_ingreso=None):
        self.id = id
        # revendedor_email eliminado
        self.lote_id = lote_id
        self.cantidad_disponible = cantidad_disponible
        self.precio_venta = precio_venta
        self.fecha_ingreso = fecha_ingreso or datetime.now()

    def __str__(self):
        return f"InventarioRevendedorDTO(lote_id={self.lote_id}, cantidad_disponible={self.cantidad_disponible})"

class PedidoRevendedorDTO:
    def __init__(self, id=None, lote_id=None, 
                 cantidad_solicitada=0, precio_total=0.0, estado=EstadoPedido.PENDIENTE,
                 fecha_pedido=None, fecha_confirmacion=None, fecha_envio=None,
                 fecha_entrega=None, direccion_envio="", notas=""):
        self.id = id
        # revendedor_email eliminado
        self.lote_id = lote_id
        self.cantidad_solicitada = cantidad_solicitada
        self.precio_total = precio_total
        self.estado = estado
        self.fecha_pedido = fecha_pedido or datetime.now()
        self.fecha_confirmacion = fecha_confirmacion
        self.fecha_envio = fecha_envio
        self.fecha_entrega = fecha_entrega
        self.direccion_envio = direccion_envio
        self.notas = notas

    def __str__(self):
        return f"PedidoRevendedorDTO(id={self.id}, estado={self.estado.value})"

class VentaRevendedorDTO:
    def __init__(self, id=None, lote_id=None, 
                 cantidad_vendida=0, precio_unitario=0.0, precio_total=0.0,
                 cliente_email="", fecha_venta=None, metodo_pago="", 
                 estado_pago="pendiente", notas=""):
        self.id = id
        # revendedor_email eliminado
        self.lote_id = lote_id
        self.cantidad_vendida = cantidad_vendida
        self.precio_unitario = precio_unitario
        self.precio_total = precio_total
        self.cliente_email = cliente_email
        self.fecha_venta = fecha_venta or datetime.now()
        self.metodo_pago = metodo_pago
        self.estado_pago = estado_pago
        self.notas = notas

    def __str__(self):
        return f"VentaRevendedorDTO(id={self.id}, precio_total={self.precio_total})"
