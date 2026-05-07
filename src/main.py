import flet as ft
from controllers.UsuarioController import AuthController
from controllers.TareaController import TareaController
from views.loginView import LoginView
from views.dashboard import DashboardView

def start(page: ft.Page):
    page.window.width = 325
    page.window.height = 615
    page.window.resizable = False
    
    auth_ctrl = AuthController()
    task_ctrl = TareaController()
    
    def route_change(route):
        page.views.clear()
        
        if page.route == "/":
            page.views.append(LoginView(page, auth_ctrl))
            
        elif page.route == "/dashboard":
            page.views.append(DashboardView(page, task_ctrl))
            
        if not page.views:
            page.views.append(
                ft.View("/", [ft.Text("Error: Ruta no encontrada")]) # type: ignore
            )
            
        page.update()
    
    def view_pop(e):
        if len(page.views) > 1:
            page.views.pop()
            top_view = page.views[-1]
            page.go(top_view.route)
    
    page.on_route_change = route_change
    page.go("/")
    route_change(page.route)

def main():
    ft.app(target=start)

if __name__ == "__main__":
    main()