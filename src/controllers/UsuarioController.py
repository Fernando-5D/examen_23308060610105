from models.usuarios import UsuarioModel
from models.schemas import UsuarioBaseSchema, UsuarioSchema
from models.database import Database
from pydantic import ValidationError

class AuthController:
    def __init__(self):
        self.model = UsuarioModel(Database())

    def registrar_usuario(self, nombre, email, password):
        try:
            nuevo_usuario = UsuarioSchema(nombre=nombre, email=email, password=password)
            success = self.model.registrar(nuevo_usuario)
            return success, "Usuario creado correctamente"
        except ValidationError as e:
            return False, e.errors()[0]['msg']

    def login(self, email, password):
        try:
            usuario_login = UsuarioBaseSchema(
                email=email,
                password=password
            )

            success = self.model.iniciar_sesion(usuario_login)

            if success:
                return usuario_login, "Login exitoso"

            return None, "Credenciales incorrectas"

        except ValidationError as e:
            return None, e.errors()[0]['msg']