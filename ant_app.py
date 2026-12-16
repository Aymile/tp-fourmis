import flet as ft
import random as rd
import math as mt
import numpy as np
import threading


class AntColony:
    def __init__(self, distances, n_ants, n_best, n_iterations, decay, alpha=1, beta=2):
        """
        Initialize the ant colony.
    
        Parameters:
        - nodes
        - distances: matrix of distances between cities, e.g. distances[i][j] is the distance between city i and city j
        - n_ants: number of ants per iteration
        - n_best: number of best paths that deposit pheromones
        - n_iterations: number of iterations of the algorithm
        - decay: pheromone evaporation rate (between 0 and 1)
        - alpha: weight of the pheromones (α)
        - beta: weight of the heuristic (β)
        """
        self.distances=distances
        self.n_ants=n_ants
        self.n_best=n_best
        self.n_iterations=n_iterations
        self.decay=decay
        self.alpha=alpha
        self.beta=beta
        self.pheromones=np.array([[1 for _ in range(len(distances))] for j in range(len(distances))])
        self.best_path=None
        self.best_distance=float("inf")
        self.n_villes=len(distances)
        self.Q=100
        self.all_indices=[i for i in range(self.n_villes)]
    def compute_path_distance(self, path):
        """
        Compute the total distance of a path.
    
        Parameters
        ----------
        path: list
            A list of indices representing a path.
    
        Returns
        -------
        float
            The total distance of the path.
        """
        d=0
        for i in range(len(path)):
            d+=self.distances[path[i-1]][path[i]]
        return d
    def generate_all_paths(self):
        """
            Generate all paths using the ant colony optimization algorithm.
            Specifically, each ant will generate its own path starting from a random node.
        
            Returns
            -------
            list
                A list of tuples, one per ant, where each tuple holds a path and its total distance.
        """
        L=[]
        for i in range(self.n_ants):
            visite=[rd.randint(0,self.n_villes)]
            while len(visite)!=self.n_villes:
                proba=self.compute_move_probabilities(visite)
                visite.append(self.choose_next_city(proba))
            L.append((visite,self.compute_path_distance(visite)))
        return L
    def compute_move_probabilities(self,path):
        proba=[]
        actuel=path[-1]
        for i in self.all_indices:
            if i in path:
                proba[i]=1
            else:
                proba[i]=(self.pheromones[actuel][i]**self.alpha)/(self.pheromones[actuel][i])
        somme=sum(proba)
        return [i/somme for i in proba]
    def choose_next_city(self,proba):
        return rd.choices(range(len(proba)),weights=proba,k=1)

    def deposit_pheromones(self,all_paths):
        trie=sorted(all_paths,key=lambda item:item[1])[:self.n_best]
        for path in trie:
            for j in range(self.n_villes):
                self.pheromones[path[0][j-1]][path[0][j]]+=self.Q/path[1]
                self.pheromones[path[0][j]][path[0][j-1]]+=self.Q/path[1]
    def evaporate_pheromones(self):
        self.pheromones*=self.decay
    def run(self, update_callback, stop_event):
        """
        Run the ant colony optimization algorithm.

        Parameters
        ----------
        update_callback: callable
            A callback function called after each iteration.
            It must take three parameters: the current iteration,
            a tuple (best_path, best_distance), and the pheromone matrix.
        stop_event: threading.Event
            An event to set in order to stop the algorithm.

        Returns
        -------
        None
        """
        all_paths=self.generate_all_paths()
        self.best_path=sorted(all_paths,key=lambda item:item[1])[0][0]
        self.deposit_pheromones(all_paths)
        self.evaporate_pheromones()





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
        return [[mt.sqrt((noeud1[0]-noeud2[0])**2+(noeud1[1]-noeud2[1])**2) for noeud2 in nodes] for noeud1 in nodes]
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