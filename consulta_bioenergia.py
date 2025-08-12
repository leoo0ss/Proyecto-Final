import flet as ft
import principal
from airtable import TablaBioenergia

def main(page: ft.Page):
    page.title = "Consulta de Registros de Bioenergía"
    page.theme_mode = "light"
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.bgcolor = ft.Colors.GREEN_50

    page.appbar = ft.AppBar(
        title=ft.Text("Consulta de Bioenergía"),
        leading=ft.Icon(ft.Icons.TABLE_VIEW_ROUNDED),
        center_title=True,
        bgcolor=ft.Colors.GREEN_700,
    )

    def go_to_main_menu(e):
        page.clean()
        principal.main(page)

    btn_volver = ft.ElevatedButton("Volver al Menú", icon=ft.Icons.ARROW_BACK, on_click=go_to_main_menu, width=200)

    # --- Tabla de Datos ---
    data_table = ft.DataTable(
        width=1100,
        border=ft.border.all(1, ft.Colors.GREEN_700),
        border_radius=10,
        heading_row_color=ft.Colors.GREEN_200,
        columns=[
            ft.DataColumn(ft.Text("Cultivo")),
            ft.DataColumn(ft.Text("Parte")),
            ft.DataColumn(ft.Text("Cantidad (Toneladas)"), numeric=True),
            ft.DataColumn(ft.Text("Área (Hectáreas)"), numeric=True),
            ft.DataColumn(ft.Text("Energía (Gigajulios)"), numeric=True),
            ft.DataColumn(ft.Text("Municipio")),
            ft.DataColumn(ft.Text("Latitud"), numeric=True),
            ft.DataColumn(ft.Text("Longitud"), numeric=True),
        ],
        rows=[]
    )

    def cargar_datos():
        try:
            registros = TablaBioenergia.all()
            if not registros:
                snackbar = ft.SnackBar(ft.Text("No se encontraron registros de bioenergía."), bgcolor=ft.Colors.BLUE_GREY_400)
                page.open(snackbar)
                return

            data_table.rows.clear()
            for reg in registros:
                fields = reg.get('fields', {})
                data_table.rows.append(
                    ft.DataRow(
                        cells=[
                            ft.DataCell(ft.Text(fields.get("cultivo", "N/A"))),
                            ft.DataCell(ft.Text(fields.get("parte", "N/A"))),
                            ft.DataCell(ft.Text(str(fields.get("cantidad", 0)))),
                            ft.DataCell(ft.Text(str(fields.get("area", 0)))),
                            ft.DataCell(ft.Text(str(fields.get("energia", 0)))),
                            ft.DataCell(ft.Text(fields.get("municipio", "N/A"))),
                            ft.DataCell(ft.Text(str(fields.get("latitud", 0)))),
                            ft.DataCell(ft.Text(str(fields.get("longitud", 0)))),
                        ]
                    )
                )
            page.update()

        except Exception as ex:
            snackbar = ft.SnackBar(ft.Text(f"Error al cargar datos: {ex}"), bgcolor=ft.Colors.RED_400)
            page.open(snackbar)

    page.add(
        ft.Column(
            [
                btn_volver,
                ft.Row([data_table], scroll=ft.ScrollMode.ALWAYS)
            ],
            spacing=20,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )

    cargar_datos() # Cargar los datos al iniciar la página
    page.update()
