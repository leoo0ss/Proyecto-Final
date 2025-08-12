import flet as ft
import principal
from airtable import TablaBioenergia

def main(page: ft.Page):
    page.title = "Agregar Registro de Bioenergía"
    page.theme_mode = "light"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.bgcolor = ft.Colors.GREEN_50

    page.appbar = ft.AppBar(
        title=ft.Text("Agregar Bioenergía"),
        leading=ft.Icon(ft.Icons.ADD_CIRCLE_OUTLINE),
        center_title=True,
        bgcolor=ft.Colors.GREEN_700,
    )

    # --- Lista para Dropdown de Municipio ---
    municipios = ["Balancán", "Cárdenas", "Centla", "Centro", "Comalcalco", "Cunduacán", "Emiliano Zapata", "Huimanguillo", "Jalapa", "Jalpa de Méndez", "Jonuta", "Macuspana", "Nacajuca", "Paraíso", "Tacotalpa", "Teapa", "Tenosique"]

    # --- Campos del Formulario ---
    txt_cultivo = ft.TextField(label="Cultivo Origen", width=350, border_color=ft.Colors.GREEN_700)
    txt_parte = ft.TextField(label="Parte Aprovechada", width=350, border_color=ft.Colors.GREEN_700)
    txt_cantidad = ft.TextField(label="Cantidad (Toneladas)", keyboard_type=ft.KeyboardType.NUMBER, width=350, border_color=ft.Colors.GREEN_700)
    txt_area = ft.TextField(label="Área de Cultivo (Hectáreas)", keyboard_type=ft.KeyboardType.NUMBER, width=350, border_color=ft.Colors.GREEN_700)
    txt_energia = ft.TextField(label="Energía (Gigajulios)", keyboard_type=ft.KeyboardType.NUMBER, width=350, border_color=ft.Colors.GREEN_700)
    dd_municipio = ft.Dropdown(label="Municipio", options=[ft.dropdown.Option(m) for m in municipios], width=350, border_color=ft.Colors.GREEN_700)
    txt_latitud = ft.TextField(label="Latitud", keyboard_type=ft.KeyboardType.NUMBER, width=350, border_color=ft.Colors.GREEN_700)
    txt_longitud = ft.TextField(label="Longitud", keyboard_type=ft.KeyboardType.NUMBER, width=350, border_color=ft.Colors.GREEN_700)

    def guardar_registro(e):
        # Validación simple
        if not all([txt_cultivo.value, txt_parte.value, txt_cantidad.value, dd_municipio.value]):
            snackbar = ft.SnackBar(ft.Text("Por favor, complete los campos obligatorios: Cultivo, Parte, Cantidad y Municipio."), bgcolor=ft.Colors.RED_400)
            page.open(snackbar)
            return
        
        try:
            nuevo_registro = {
                "cultivo": txt_cultivo.value,
                "parte": txt_parte.value,
                "cantidad": float(txt_cantidad.value),
                "area": float(txt_area.value) if txt_area.value else 0,
                "energia": float(txt_energia.value) if txt_energia.value else 0,
                "municipio": dd_municipio.value,
                "latitud": float(txt_latitud.value) if txt_latitud.value else 0,
                "longitud": float(txt_longitud.value) if txt_longitud.value else 0
            }
            TablaBioenergia.create(nuevo_registro)
            snackbar = ft.SnackBar(ft.Text("¡Registro guardado con éxito!"), bgcolor=ft.Colors.GREEN_700)
            page.open(snackbar)
            # Limpiar campos
            for field in [txt_cultivo, txt_parte, txt_cantidad, txt_area, txt_energia, dd_municipio, txt_latitud, txt_longitud]:
                field.value = None
            page.update()

        except Exception as ex:
            snackbar = ft.SnackBar(ft.Text(f"Error al guardar: {ex}"), bgcolor=ft.Colors.RED_400)
            page.open(snackbar)

    def go_to_main_menu(e):
        page.clean()
        principal.main(page)

    btn_guardar = ft.FilledButton("Guardar Registro", icon=ft.Icons.SAVE, on_click=guardar_registro, width=350)
    btn_volver = ft.ElevatedButton("Volver al Menú", icon=ft.Icons.ARROW_BACK, on_click=go_to_main_menu, width=350)

    page.add(
        ft.Column(
            [
                txt_cultivo,
                txt_parte,
                txt_cantidad,
                txt_area,
                txt_energia,
                dd_municipio,
                txt_latitud,
                txt_longitud,
                ft.Row([btn_guardar, btn_volver], alignment=ft.MainAxisAlignment.CENTER, spacing=10)
            ],
            spacing=15,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            scroll=ft.ScrollMode.AUTO
        )
    )
    page.update()
