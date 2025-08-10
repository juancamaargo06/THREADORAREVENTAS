from modulos.reventa.acceso_datos.reventa_dto import LoteDTO, InventarioRevendedorDTO, PedidoRevendedorDTO, VentaRevendedorDTO

class ReventaSubject:
    def __init__(self):
        self._observadores = []
    
    def agregar_observador(self, observador):
        self._observadores.append(observador)
    
    def eliminar_observador(self, observador):
        if observador in self._observadores:
            self._observadores.remove(observador)
    
    def notificar_lote_creado(self, lote: LoteDTO):
        for observador in self._observadores:
            observador.actualizar(lote, "lote_creado")
    
    def notificar_lote_actualizado(self, lote: LoteDTO):
        for observador in self._observadores:
            observador.actualizar(lote, "lote_actualizado")
    
    def notificar_lote_eliminado(self, lote: LoteDTO):
        for observador in self._observadores:
            observador.actualizar(lote, "lote_eliminado")
    
    def notificar_inventario_agregado(self, inventario: InventarioRevendedorDTO):
        for observador in self._observadores:
            observador.actualizar(inventario, "inventario_agregado")
    
    def notificar_inventario_actualizado(self, inventario: InventarioRevendedorDTO):
        for observador in self._observadores:
            observador.actualizar(inventario, "inventario_actualizado")
    
    def notificar_pedido_creado(self, pedido: PedidoRevendedorDTO):
        for observador in self._observadores:
            observador.actualizar(pedido, "pedido_creado")
    
    def notificar_estado_pedido_cambiado(self, pedido_id: int, nuevo_estado: str):
        for observador in self._observadores:
            observador.actualizar(f"Pedido #{pedido_id}: {nuevo_estado}", "estado_pedido_cambiado")
    
    def notificar_venta_registrada(self, venta: VentaRevendedorDTO):
        for observador in self._observadores:
            observador.actualizar(venta, "venta_registrada")
