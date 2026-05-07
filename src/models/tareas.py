from .database import Database

class TareaModel:
    def __init__(self):
        self.db = Database()
    
    def listar_por_usuario(self, id_usuario):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            """SELECT * FROM tareas WHERE id_usuario = %s
            ORDER BY fecha_limite ASC""", (id_usuario,)
        )
        
        result = cursor.fetchall()
        conn.close()
        return result

    def crear(self, id_usuario, titulo, descripcion, prioridad, clasificacion):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """INSERT INTO tareas (id_usuario, titulo, desc, prioridad, clasificacion)
            VALUES (%s, %s, %s, %s, %s)""", (id_usuario, titulo, descripcion, prioridad, clasificacion)
        )
        
        conn.commit()
        conn.close()
