import flet as ft
from airtable import TablaUsuario
import principal

def main(page: ft.Page):
    page.title = "Consulta de Usuarios"
    page.theme_mode = "light"
    page.bgcolor = ft.Colors.GREEN_50

    page.appbar = ft.AppBar(
        title=ft.Text("Consulta de Usuarios Registrados"),
        leading=ft.Icon(ft.Icons.PEOPLE_OUTLINE),
        center_title=True,
        bgcolor=ft.Colors.GREEN_700,
    )

    def go_to_main_menu(e):
        page.clean()
        principal.main(page)

    # Tabla de usuarios
    encabezado = [
        ft.DataColumn(ft.Text("Clave", weight=ft.FontWeight.BOLD)),
        ft.DataColumn(ft.Text("Contraseña", weight=ft.FontWeight.BOLD)),
        ft.DataColumn(ft.Text("Nombre", weight=ft.FontWeight.BOLD)),
        ft.DataColumn(ft.Text("Administrador", weight=ft.FontWeight.BOLD))
    ]

    filas = []
    try:
        datos = TablaUsuario.all()
        for d in datos:
            is_admin = d['fields'].get("admin", False)
            admin_icon = ft.Icon(
                name=ft.Icons.CHECK_CIRCLE, 
                color=ft.Colors.GREEN_700
            ) if is_admin else ft.Icon(
                name=ft.Icons.CANCEL, 
                color=ft.Colors.RED_700
            )

            filas.append(
                ft.DataRow([
                    ft.DataCell(ft.Text(d['fields'].get("clave"))),
                    ft.DataCell(ft.Text("********")), # Ocultar contraseña
                    ft.DataCell(ft.Text(d['fields'].get("nombre"))),
                    ft.DataCell(admin_icon)
                ])
            )
    except Exception as ex:
        page.add(ft.Text(f"Error al cargar usuarios: {ex}", color=ft.Colors.RED))

    tbl_usuarios = ft.DataTable(
        columns=encabezado,
        rows=filas,
        border=ft.border.all(1, ft.Colors.GREEN_900),
        border_radius=ft.border_radius.all(10),
        heading_row_color=ft.Colors.GREEN_100,
        width=700
    )

    btn_volver = ft.ElevatedButton(
        "Volver al Menú", 
        icon=ft.Icons.ARROW_BACK, 
        on_click=go_to_main_menu
    )

    page.add(
        ft.Column(
            [tbl_usuarios, btn_volver],
            spacing=20,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            scroll=ft.ScrollMode.AUTO
        )
    )
    page.update()