import flet as ft
from controllers.UsuarioController import AuthController

def LoginView(page: ft.Page, auth_controller: AuthController):
    email_input = ft.TextField(label="Correo Electronico", border=ft.InputBorder.OUTLINE, icon=ft.Icons.EMAIL, border_radius=5)
    pass_input = ft.TextField( label="Contraseña", border=ft.InputBorder.OUTLINE, password=True, can_reveal_password=True, icon=ft.Icons.LOCK, border_radius=5)
    mensaje_recuperacion = ft.Text("Correo de recuperacion enviado", visible=False)

    def mostrar_mensaje(e):
        mensaje_recuperacion.visible = True
        page.update()

    def cerrar_alerta(e):
        alerta.open = False
        page.update()

    alerta = ft.AlertDialog( title=ft.Text("Error"),
        content=ft.Text("Tus datos son incorrectos"),
        actions=[
            ft.TextButton("Cerrar", on_click=cerrar_alerta)
        ]
    )

    def login_click():
        if not email_input.value or not pass_input.value:
            snack = ft.SnackBar(
                content=ft.Text("Por favor llene todos los campos"),
                open=True
            )

            page.overlay.append(snack)
            page.update()
            return

        user, msg = auth_controller.login(
            email_input.value,
            pass_input.value
        )

        if user:
            alerta = ft.AlertDialog(
                ft.Text("Sesion iniciada correctamente", color=ft.Colors.GREEN),
                open=True
            )
            
            page.overlay.append(alerta)
            page.update()
            
            page.session.store.set("user", {"email": email_input.value})
            page.go("/dashboard")
        else:
            alerta = ft.AlertDialog(
                ft.Text(msg),
                open=True
            )
            
            page.overlay.append(alerta)
            page.update()

    login_button = ft.ElevatedButton(
        "Iniciar",
        on_click=lambda _: login_click(),
        width=350,
        bgcolor=ft.Colors.BLACK,
        color=ft.Colors.WHITE
    )

    return ft.View(
        route="/",
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Column(
                [
                    ft.Text("Iniciar Sesión",size=30,weight=ft.FontWeight.BOLD),
                        email_input,
                        pass_input,
                        login_button,
                        ft.TextButton("Olvidaste la contraseña?", on_click=mostrar_mensaje),
                        mensaje_recuperacion,
                        ft.TextButton("Ya tengo una cuenta",on_click=lambda _: page.go("/registro")
                    )
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=20
            )
        ]
    )