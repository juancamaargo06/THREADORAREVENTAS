import json
import pymysql
import psycopg2

class ConexionDB:
    def __init__(self):
        with open("modulos/comentarios/configuracion/config.json") as f:
            self.config = json.load(f)
        self.motor = self.config.get("db_engine")

    def obtener_conexion(self):
        if self.motor == "mysql":
            return pymysql.connect(
                host=self.config["host"],
                port=self.config["port"],
                user=self.config["user"],
                password=self.config["password"],
                database=self.config["database"]
            )
        elif self.motor == "postgres":
            return psycopg2.connect(
                host=self.config["host"],
                port=self.config["port"],
                user=self.config["user"],
                password=self.config["password"],
                dbname=self.config["database"]
            )
        else:
            raise ValueError("Motor de base de datos no soportado")
