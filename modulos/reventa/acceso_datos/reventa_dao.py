from modulos.reventa.acceso_datos.reventa_dto import LoteDTO
from modulos.comentarios.acceso_datos.conexion import ConexionDB
from datetime import datetime
from typing import List, Optional

class ReventaDAOMySQL:

    def guardar_lote(self, lote: LoteDTO) -> LoteDTO:
        conn = None
        cursor = None
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = """
                INSERT INTO lotes (nombre, descripcion, cantidad_piezas, precio_lote, 
                                  categoria, estado, fecha_creacion, revendedor_email)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            valores = (
                lote.nombre,
                lote.descripcion,
                lote.cantidad_piezas,
                lote.precio_lote,
                lote.categoria,
                lote.estado.value if hasattr(lote.estado, 'value') else lote.estado,
                lote.fecha_creacion,
                lote.revendedor_email
            )
            cursor.execute(query, valores)
            conn.commit()
            lote.id = cursor.lastrowid
            return lote
        except Exception as e:
            print(f"[guardar_lote] Error: {e}")
            raise
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    def obtener_todos_lotes(self) -> List[LoteDTO]:
        conn = None
        cursor = None
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = "SELECT id, nombre, descripcion, cantidad_piezas, precio_lote, categoria, estado, fecha_creacion, revendedor_email FROM lotes WHERE estado = 'disponible' ORDER BY fecha_creacion DESC"
            cursor.execute(query)
            resultados = cursor.fetchall()

            return [
                LoteDTO(
                    id=row[0],
                    nombre=row[1],
                    descripcion=row[2],
                    cantidad_piezas=row[3],
                    precio_lote=row[4],
                    categoria=row[5],
                    estado=row[6],
                    fecha_creacion=row[7],
                    revendedor_email=row[8]
                ) for row in resultados
            ]
        except Exception as e:
            print(f"[obtener_todos_lotes] Error: {e}")
            raise
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    def obtener_lote_por_id(self, lote_id: int) -> Optional[LoteDTO]:
        conn = None
        cursor = None
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = "SELECT id, nombre, descripcion, cantidad_piezas, precio_lote, categoria, estado, fecha_creacion, revendedor_email FROM lotes WHERE id = %s"
            cursor.execute(query, (lote_id,))
            row = cursor.fetchone()

            if not row:
                return None

            return LoteDTO(
                id=row[0],
                nombre=row[1],
                descripcion=row[2],
                cantidad_piezas=row[3],
                precio_lote=row[4],
                categoria=row[5],
                estado=row[6],
                fecha_creacion=row[7],
                revendedor_email=row[8]
            )
        except Exception as e:
            print(f"[obtener_lote_por_id] Error: {e}")
            raise
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    def actualizar_lote(self, lote: LoteDTO) -> bool:
        conn = None
        cursor = None
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = """
                UPDATE lotes 
                SET nombre = %s, descripcion = %s, cantidad_piezas = %s,
                    precio_lote = %s, categoria = %s, estado = %s, fecha_actualizacion = %s
                WHERE id = %s
            """
            valores = (
                lote.nombre,
                lote.descripcion,
                lote.cantidad_piezas,
                lote.precio_lote,
                lote.categoria,
                lote.estado.value if hasattr(lote.estado, 'value') else lote.estado,
                datetime.now(),
                lote.id
            )
            cursor.execute(query, valores)
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"[actualizar_lote] Error: {e}")
            raise
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    def eliminar_lote(self, lote_id: int) -> bool:
        conn = None
        cursor = None
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = "DELETE FROM lotes WHERE id = %s"
            cursor.execute(query, (lote_id,))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"[eliminar_lote] Error: {e}")
            raise
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()
