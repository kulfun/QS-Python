import flet as ft


def main(page: ft.Page):
    
    output_text = ft.Text("")

    def on_text_change(e):
        output_text.value = e.control.value
        page.update()



    page.add(
        ft.SafeArea(
            content=ft.Container(
                padding=20,
                expand=True,
                alignment=ft.Alignment.CENTER,
                 content=ft.ResponsiveRow(
                  alignment=ft.MainAxisAlignment.CENTER,
                    controls =[
                        ft.Container(
                            col={"xs": 12, "md": 6, "lg": 4},
                            content=ft.Container(
                                
                                height = 420,
                                border_radius=8,
                                bgcolor="#fffdd0",
                                border=ft.Border.all(1, ft.Colors.BLACK),
                                padding=12,
                                alignment=ft.Alignment.CENTER,
                            
                                content=ft.Column(
                                    tight=True,
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    controls=[
                                    ft.TextField(
                                        hint_text="Enter Default Gateway of Your Router: ",
                                        border_color=ft.Colors.BLACK,
                                        on_change=on_text_change

                                    ),         
                                output_text
                            ]
                         )
                       ) 
                    )
                ]
            ),  
        )
    )
)


ft.run(main)