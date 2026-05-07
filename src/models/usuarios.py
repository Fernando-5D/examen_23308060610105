import bcrypt
import mysql.connector
from .database import Database

class UsuarioModel:
    def __init__(self, db: Database):
        self.db = db
    
    def registrar(self, data_usuario):
        salt = bcrypt.gensalt()
        hashed_pw = bcrypt.hashpw(data_usuario.password.encode('utf-8'), salt)
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO usuarios (nombre, email, passw) VALUES (%s, %s, %s)",
                (data_usuario.name, data_usuario.email, hashed_pw.decode('utf-8'))
            )
            conn.commit()
            return True
        except mysql.connector.Error as err:
            print(f"Error en la base de datos: {err}")
            return False
        finally:
            conn.close()
    
    def iniciar_sesion(self, usuario_data):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)

        try:
            query = "SELECT * FROM usuarios WHERE email = %s"
            values = (usuario_data.email,)

            cursor.execute(query, values)
            usuario_encontrado = cursor.fetchone()

            if usuario_encontrado:
                if bcrypt.checkpw(usuario_data.password.encode('utf-8'), usuario_encontrado['passw'].encode('utf-8')):
                    return True

            return False

        except mysql.connector.Error as err:
            print(f"Error en la base de datos: {err}")
            return False

        finally:
            cursor.close()
            conn.close()
    
    def validar_login(self, email, password):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
        user = cursor.fetchone()
        conn.close()
        
        if user and bcrypt.checkpw(password.encode('utf-8'), user['passw'].encode('utf-8')):
            return user
        
        return None
