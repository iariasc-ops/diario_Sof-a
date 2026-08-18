from dataclasses import field
import flet as ft 

def main(pagina: ft.Page):
    pagina.title = "Calc App"
    
    pagina.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    pagina.VERTICAL_alignment = ft.MainAxisAlignment.CENTER
    resultado = ft.Text(value="0", color=ft.Colors.WHITE, size=20)
    
    operando_1 = None
    operador = None
    nuevo_numero = True
    
    def boton_presionando(evento):
        nonlocal operando_1, operador, nuevo_numero
        dato = evento.control.content 
        
        if dato == "AC":
            resultado.value = "0"
            operando_1 = None
            operador = None
            nuevo_numero = True
        elif dato.isdigit():
            resultado.value = dato if nuevo_numero else resultado.value + dato
            nuevo_numero = False
        elif dato == "+":
            operando_1 = float(resultado.value)
            operador = dato 
            nuevo_numero = True 
        elif dato == "=" and operador == "+" and operando_1 is not None:
            resultado.value = str(operando_1 + float(resultado.value)) 
            operando_1 = None
            operador = None
            nuevo_numero = True
            
        pagina.update()
        
    @ft.control
    class CalcButton(ft.Button):
        expan: int = field(default_factory=lambda: 1)
    
    @ft.control
    class DigitButton(CalcButton):
        bgcolor: ft.Colors = ft.Colors.WHITE_24
        color: ft.Colors = ft.Colors.WHITE
    
    @ft.control
    class ActionButton(CalcButton):
        bgcolor: ft.Colors = ft.Colors.PURPLE_200
        color: ft.Colors = ft.Colors.WHITE
    
    @ft.control
    class ExtraActionButton(CalcButton):
        bgcolor: ft.Colors = ft.Colors.PURPLE_50
        color: ft.Colors = ft.Colors.BLACK
        
    fila_pantalla = ft.Row(controls=[resultado], alignment=ft.MainAxisAlignment.END)
    
    fila_1 = ft.Row(
        controls=[
            ExtraActionButton(content="AC", on_click=boton_presionando), 
            ExtraActionButton(content="+/-",  on_click=boton_presionando), 
            ExtraActionButton(content="%",  on_click=boton_presionando), 
            ActionButton(content="/",  on_click=boton_presionando),
        ],
    )
    
    fila_2 = ft.Row(
        controls=[
            DigitButton(content="7",  on_click=boton_presionando), 
            DigitButton(content="8",  on_click=boton_presionando), 
            DigitButton(content="9",  on_click=boton_presionando), 
            ActionButton(content="*",  on_click=boton_presionando),
            ],
    )
    
    fila_3 = ft.Row(
        controls=[
            DigitButton(content="4",  on_click=boton_presionando), 
            DigitButton(content="5",  on_click=boton_presionando), 
            DigitButton(content="6",  on_click=boton_presionando), 
            ActionButton(content="-",  on_click=boton_presionando),
            ],
    )
    
    fila_4 = ft.Row(
        controls=[
            DigitButton(content="1",  on_click=boton_presionando), 
            DigitButton(content="2",  on_click=boton_presionando), 
            DigitButton(content="3",  on_click=boton_presionando), 
            ActionButton(content="+",  on_click=boton_presionando),
        ],
    )
    fila_5 = ft.Row(
        controls=[
            DigitButton(content="0", expand=2, on_click=boton_presionando), 
            DigitButton(content=".",  on_click=boton_presionando), 
            ActionButton(content="=",  on_click=boton_presionando),
        ],
    )
    
    contenido_calculadora = ft.Column(
        controls=[fila_pantalla, fila_1, fila_2, fila_3, fila_4, fila_5]
    )
    
    pagina.add(ft.Container(width=350, bgcolor=ft.Colors.PURPLE_100,
        border_radius=ft.BorderRadius.all(20), padding=20,
        content=contenido_calculadora))
    
if __name__ == "__main__":
    ft.run(main)