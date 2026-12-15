import flet as ft
import random as rd
import math as mt


def main(page: ft.Page):
    nodes = []
    distances=[]

    def generate_nodes():
        nonlocal nodes,distances
        try:
            num_nodes = max(1, int(noeuds.value))
        except (ValueError, TypeError):
            num_nodes = 20
        nodes = [(rd.uniform(50, 550), rd.uniform(50, 450)) for _ in range(num_nodes)]
        draw_graph()
        compute_distances()

    def draw_graph():
        shapes = []
        for index, (x, y) in enumerate(nodes):
            shapes.append(
                ft.Container(
                    border_radius=10,
                    width=20,
                    height=20,
                    left=x - 10,
                    top=y - 10,
                    content=ft.Text(str(index), size=10, color="white"),
                    bgcolor="green",
                    alignment=ft.Alignment.CENTER,
                )
            )
        tableau.content = ft.Stack(controls=shapes, width=600, height=500)
        page.update()


    def compute_distances():
        L=[]
        for noeud1 in nodes:
            L.append([mt.sqrt((noeud1[0]-noeud2[0])**2+(noeud1[1]-noeud2[1])**2) for noeud2 in nodes])
        return L
    page.title = "Ant Colony Algorithm"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20

    title = ft.Text("Algorithm Visualization", size=24)

    boutton = ft.Button("Generate Graph", on_click=lambda e: generate_nodes())

    noeuds = ft.TextField(label="Nombre de noeuds", value="20", width=150)
    fourmis = ft.TextField(label="Nombre de fourmis", value="15", width=150)
    iteration = ft.TextField(label="Nombre d'itérations", value="100", width=150)
    ligne = ft.Row([noeuds, fourmis, iteration, boutton], wrap=True)

    tableau = ft.Container(
        width=600,
        height=500,
        bgcolor="lightblue",
        border=ft.Border.all(2, "blue"),
    )

    statut = ft.Text("Ready to start", size=16, color="green")
    separateur = ft.Divider()

    page.add(
        ft.Column([
            title,
            ligne,
            separateur,
            statut,
            tableau,
        ])
    )


if __name__ == "__main__":
    ft.run(main)