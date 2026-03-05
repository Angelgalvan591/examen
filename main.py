import flet as ft

def main(page: ft.Page):
    page.title = "Registro de Participantes"
    page.padding = 20

    titulo = ft.Text(
        "REGISTRO DE PARTICIPANTES",
        size=30,
        color=ft.Colors.BLUE,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER
    )

    nombre = ft.TextField(label="Nombre completo")
    correo = ft.TextField(label="Correo electrónico")

    taller = ft.Dropdown(
        label="Taller de interés",
        options=[
            ft.dropdown.Option("Python para Principiantes"),
            ft.dropdown.Option("Flet Intermedio"),
            ft.dropdown.Option("Análisis de Datos con Pandas"),
        ],
    )

    modalidad_pago = ft.RadioGroup(
        content=ft.Column([
            ft.Text("Modalidad de pago"),
            ft.Radio(value="Pago completo", label="Pago completo"),
            ft.Radio(value="Pago por cuotas", label="Pago por cuotas"),
        ]),
        value="Pago completo"
    )

    requiere_pc = ft.Checkbox(label="Requiere computadora portátil")

    nivel_texto = ft.Text("Nivel: 1")

    def slider_changed(e):
        nivel_texto.value = f"Nivel: {int(e.control.value)}"
        page.update()

    nivel = ft.Slider(min=1, max=5, divisions=4, value=1, on_change=slider_changed)

    resumen = ft.Text(size=16, color=ft.Colors.BLUE)

    def mostrar_resumen(e):
        resumen.value = f"""
--- FICHA DEL PARTICIPANTE ---

Nombre: {nombre.value}
Email: {correo.value}
Taller: {taller.value}
Pago: {modalidad_pago.value}
Requiere Portátil: {"Sí" if requiere_pc.value else "No"}
Nivel de Experiencia: {int(nivel.value)}

--- Gracias por su registro ---
"""
        page.update()

    boton = ft.ElevatedButton(
        "Mostrar Ficha del Participante",
        on_click=mostrar_resumen,
        bgcolor=ft.Colors.GREEN_400
    )

    page.add(
        ft.Column(
            [
                titulo,
                nombre,
                correo,
                taller,
                modalidad_pago,
                requiere_pc,
                nivel_texto,
                nivel,
                boton,
                resumen
            ],
            spacing=15
        )
    )

ft.app(target=main)