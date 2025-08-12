import flet as ft
from airtable import TablaUsuario
import Login
import principal
import time

def main(page: ft.Page, from_menu: bool = False):
    page.title = "Registro de Nuevo Usuario"
    page.theme_mode = "light"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.bgcolor = ft.Colors.GREEN_50

    def guardar_usuario(e):
        if not all([txt_clave.value, txt_contra.value, txt_contra2.value, txt_nombre.value]):
            snackbar = ft.SnackBar(ft.Text("Todos los campos son obligatorios"), bgcolor=ft.Colors.RED_400)
            page.open(snackbar)
            return

        if txt_contra.value != txt_contra2.value:
            snackbar = ft.SnackBar(ft.Text("Las contraseñas no coinciden"), bgcolor=ft.Colors.RED_400)
            page.open(snackbar)
            return

        try:
            nuevo_usuario = {
                "clave": txt_clave.value,
                "contra": txt_contra.value,
                "nombre": txt_nombre.value,
                "admin": chk_admin.value
            }
            TablaUsuario.create(nuevo_usuario)
            snackbar = ft.SnackBar(ft.Text("¡Usuario registrado con éxito! Serás redirigido al Login."), bgcolor=ft.Colors.GREEN_700)
            page.open(snackbar)
            page.update()
            time.sleep(2)
            page.clean()
            Login.main(page)
        except Exception as ex:
            snackbar = ft.SnackBar(ft.Text(f"Error al guardar: {ex}"), bgcolor=ft.Colors.RED_400)
            page.open(snackbar)

    def go_back(e):
        page.clean()
        if from_menu:
            principal.main(page)
        else:
            Login.main(page)

    # Componentes con diseño mejorado
    txt_titulo = ft.Text("Crear una Nueva Cuenta", size=28, weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_900)
    txt_clave = ft.TextField(label="Clave de Usuario", width=350, border_color=ft.Colors.GREEN_700)
    txt_contra = ft.TextField(label="Contraseña", password=True, width=350, can_reveal_password=True, border_color=ft.Colors.GREEN_700)
    txt_contra2 = ft.TextField(label="Confirmar Contraseña", password=True, width=350, can_reveal_password=True, border_color=ft.Colors.GREEN_700)
    txt_nombre = ft.TextField(label="Nombre Completo", width=350, border_color=ft.Colors.GREEN_700)
    chk_admin = ft.Checkbox(label="¿Es administrador?")
    btn_guardar = ft.FilledButton("Crear Cuenta", icon=ft.Icons.PERSON_ADD, width=350, on_click=guardar_usuario)
    btn_volver_text = "< Volver al Menú Principal" if from_menu else "< Volver al Inicio de Sesión"
    btn_volver = ft.TextButton(
        btn_volver_text,
        on_click=go_back,
        style=ft.ButtonStyle(color=ft.Colors.GREEN_800)
    )

    page.add(
        ft.Column(
            [
                txt_titulo,
                txt_clave,
                txt_contra,
                txt_contra2,
                txt_nombre,
                chk_admin,
                btn_guardar,
                btn_volver
            ],
            spacing=15,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )
    page.update()
