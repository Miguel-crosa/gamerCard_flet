from flet.controls import border_radius
import flet as ft


def main(page: ft.Page):
    # Configurações da Janela
    page.title = "Gamer Card"
    page.bgcolor = "1E1E1E"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    # Cabeçalho: Avatar (Emoji) e Nome do Lado
    cabecalho = ft.Row(
        controls=[
            ft.Text("👻", size=60),  # Emoji a prova de erros
            ft.Column(
                controls=[
                    ft.Text("MGL", size=24,
                            weight="bold", color="white"),
                    ft.Text("Nível 25 - Necromante",
                            size=24, color="grey300"),
                ], spacing=2
            )
        ],
        alignment=ft.MainAxisAlignment.CENTER
    )

    # Status: Barra de HP, MP e XP
    status_bar = ft.Row(
        controls=[
            ft.Container(
                content=ft.Text(
                    "HP: 50", text_align=ft.TextAlign.CENTER, weight="bold"),
                bgcolor="red400", padding=10, border_radius=8, expand=0
            ),
            ft.Container(
                content=ft.Text(
                    "MP: 355", text_align=ft.TextAlign.CENTER, weight="bold"),
                bgcolor="blue400", padding=10, border_radius=8, expand=2
            ),
            ft.Container(
                content=ft.Text(
                    "XP: 200", text_align=ft.TextAlign.CENTER, weight="bold"),
                bgcolor="amber600", padding=10, border_radius=8, expand=3
            ),
        ],
        spacing=10,
    )

    # BOTOES AÇÕES DO JOGADOR
    botoes_acao = ft.Row(
        controls=[
            ft.Button(
                content="Adicionar Amigo",
                bgcolor="blue400",
                color="white",
                expand=1
            ),
            ft.Button(
                content="Convidar a Sala",
                bgcolor="red",
                color="white",
                expand=1
            ),
        ],
        spacing=20,
        alignment=ft.MainAxisAlignment.CENTER
    )

    # CARTÂO PRINCIPAL
    cartao = ft.Container(
        content=ft.Column(
            controls=[
                cabecalho,
                status_bar,
                botoes_acao,
            ],
            spacing=20,
        ),
        bgcolor="#2E2E2E",
        padding=40,
        border_radius=16,
        width=450,
        shadow=ft.BoxShadow(
            blur_radius=30,
            color="black45",
            offset=ft.Offset(0, 10),
        )
    )

    page.add(cartao)


ft.run(main)
