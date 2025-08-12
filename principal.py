import flet as ft
import alta_usuarios
import consulta_usuario
import alta_bioenergia
import consulta_bioenergia
import Login

def main(page: ft.Page):
    page.title = "Menú Principal"
    page.theme_mode = "light"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    page.appbar = ft.AppBar(
        title=ft.Text("SISTEMA DE GESTIÓN DE BIOENERGÍA"),
        leading=ft.Icon(ft.Icons.GRASS),
        center_title=True,
        bgcolor=ft.Colors.GREEN_700,
    )

    def navigate_to_add_user(e):
        page.clean()
        alta_usuarios.main(page, from_menu=True)

    def navigate_to(module):
        page.clean()
        module.main(page)

    def logout(e):
        page.clean()
        Login.main(page)

    # Crear botones del menú
    btn_add_user = ft.FilledButton("Agregar Usuario", icon=ft.Icons.PERSON_ADD, on_click=navigate_to_add_user, width=250)
    btn_view_users = ft.FilledButton("Consultar Usuarios", icon=ft.Icons.PEOPLE, on_click=lambda e: navigate_to(consulta_usuario), width=250)
    btn_add_bio = ft.FilledButton("Agregar Bioenergía", icon=ft.Icons.ADD_CIRCLE, on_click=lambda e: navigate_to(alta_bioenergia), width=250)
    btn_view_bio = ft.FilledButton("Consultar Bioenergías", icon=ft.Icons.FIND_IN_PAGE, on_click=lambda e: navigate_to(consulta_bioenergia), width=250)
    btn_logout = ft.ElevatedButton("Cerrar Sesión", icon=ft.Icons.LOGOUT, on_click=logout, width=250)

    page.add(
        ft.Column(
            [
                btn_add_user,
                btn_view_users,
                btn_add_bio,
                btn_view_bio,
                btn_logout
            ],
            spacing=20,
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )
    page.update()

# Ejecutar la app solo si es el archivo principal
if __name__ == "__main__":
    ft.app(target=main)