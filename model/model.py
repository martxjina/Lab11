import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.lista_stazioni = None
        self.dizionario_stazioni = {}
        self.lista_tratte = None
        self.dizionario_tratte = {}

    def get_stazioni(self):
        if self.lista_stazioni is None:
            dao = DAO()
            self.lista_stazioni = dao.read_all_stazioni()
        for stazione in self.lista_stazioni:
            self.dizionario_stazioni[stazione.id] = stazione
        return self.lista_stazioni

    def get_tratte(self):
        if self.lista_tratte is None:
            dao = DAO()
            self.lista_tratte = dao.read_all_tratte()
        for tratta in self.lista_tratte:
            self.dizionario_tratte[tratta.id] = tratta
        return self.lista_tratte


    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G.clear()
        stazioni = self.get_stazioni()
        for stazione in stazioni:
            self.G.add_node(stazione)
        collegamenti = self.get_tratte()
        for collegamento in collegamenti:
            if collegamento['anno'] <= year:

        return

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO
