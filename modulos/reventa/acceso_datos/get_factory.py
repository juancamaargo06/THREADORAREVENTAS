from modulos.reventa.acceso_datos.reventa_dao import ReventaDAOMySQL

def obtener_fabrica():
    # Aquí podrías elegir entre MySQL o Postgres según config
    return ReventaDAOMySQL() 