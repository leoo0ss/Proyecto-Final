import flet as ft
import principal as pr
import alta_usuarios
from pyairtable.formulas import match
from airtable import TablaUsuario

def main(page: ft.Page):

    def ingresar(e: ft.ControlEvent):
        usuario = txt_usuario.value
        password = txt_contra.value
        if not usuario or not password:
            snackbar = ft.SnackBar(ft.Text("Por favor, ingrese usuario y contraseña"), bgcolor=ft.Colors.RED_400)
            page.open(snackbar)
            return

        try:
            formula = match({"clave": usuario, "contra": password})
            registro = TablaUsuario.first(formula=formula)

            if registro:
                page.clean()
                pr.main(page)
            else:
                snackbar = ft.SnackBar(ft.Text("Usuario o contraseña incorrectos"), bgcolor=ft.Colors.RED_400)
                page.open(snackbar)
        except Exception as ex:
            snackbar = ft.SnackBar(ft.Text(f"Error de Airtable: {ex}"), bgcolor=ft.Colors.RED_400)
            page.open(snackbar)

    def go_to_register(e):
        page.clean()
        alta_usuarios.main(page)

    # Configuración de la página
    page.title = "Bioenergía Tabasco - Inicio de Sesión"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.theme_mode = "light"
    page.bgcolor = ft.Colors.GREEN_50

    # Componentes de la página con diseño mejorado
    logo = ft.Icon(ft.Icons.GRASS, size=80, color=ft.Colors.GREEN_800)
    txt_bienvenido = ft.Text("Bienvenido al Sistema", size=30, weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_900)
    txt_usuario = ft.TextField(label="Usuario", width=350, border_color=ft.Colors.GREEN_700)
    txt_contra = ft.TextField(label="Contraseña", password=True, width=350, can_reveal_password=True, border_color=ft.Colors.GREEN_700)
    btn_login = ft.FilledButton(
        text="Iniciar Sesión",
        icon=ft.Icons.LOGIN,
        width=350,
        on_click=ingresar
    )
    link_register = ft.TextButton("¿No tienes cuenta? Regístrate aquí", on_click=go_to_register)

    page.add(
        ft.Column(
            [
                logo,
                txt_bienvenido,
                txt_usuario,
                txt_contra,
                btn_login,
                link_register
            ],
            spacing=20,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )
    page.update()

#inicio de la aplicacion
if __name__== "__main__":
    ft.app(target=main, view=ft.AppView.WEB_BROWSER)

