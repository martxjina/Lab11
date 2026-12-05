import networkx as nx
from networkx.algorithms.components import number_connected_components

from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.lista_stazioni = []
        self.dizionario_stazioni = {}
        self.lista_tratte = None
        self.dizionario_tratte = {}


    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G.clear()
        if len(self.lista_stazioni) != 0:
            pass
        else:
            self.lista_stazioni = DAO.read_all_stazioni()
            for s in self.lista_stazioni:
                self.dizionario_stazioni[s.id] = s

        tratte = DAO.read_tratte(year)
        print("Totale tratte dal DB: ", len(tratte))
        print("Totale stazioni caricate: ", len(self.lista_stazioni))

        tratte_filtrate = [t for t in tratte if int(t.anno) <= year]
        print(f"Tratte con anno <= {year}: ", len(tratte_filtrate))

        for t in tratte_filtrate:
            s1 = self.dizionario_stazioni.get(t.id_stazione1)
            s2 = self.dizionario_stazioni.get(t.id_stazione2)
            if s1 is not None and s2 is not None:
                self.G.add_edge(s1, s2)
            else:
                print("Stazioni mancate per tratta: ", t.id_stazione1, t.id_stazione2)

        return self.G

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return list(self.G.nodes)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return len(list(self.G.neighbors(node)))

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return number_connected_components(self.G)

    def get_reachable_bfs_tree(self, start):
        # METODO 1: bfs_tree() di NetworkX -> visita un ampiezza
        tree = nx.bfs_tree(self.G, start)
        raggiungibili_bfs = []
        for n in tree.nodes:
            if n != start:
                raggiungibili_bfs.append(n)

        return raggiungibili_bfs

    def get_reachable_recursive(self, start):
        # METODO 2: Algoritmo ricorsivo DFS
        visitati = []

        def ricorsione(nodo):
            visitati.append(nodo)
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    ricorsione(vicino)
        ricorsione(start)

        raggiungibili_rec = []
        for n in visitati:
            if n != start:
                raggiungibili_rec.append(n)

        return raggiungibili_rec


    def get_reachable_iterative(self, start):
        # METODO 3: algoritmo iterativo con visitati e da visitare
        visitati = []
        da_visitare = [start]
        while len(da_visitare) > 0:
            nodo = da_visitare.pop()
            if nodo not in visitati:
                visitati.append(nodo)
                for vicino in self.G.neighbors(nodo):
                    if vicino not in visitati:
                        da_visitare.append(vicino)

        raggiungibili_iter = []
        for n in visitati:
            if n != start:
                raggiungibili_iter.append(n)

        return raggiungibili_iter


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
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_recursive(start)
        c = self.get_reachable_iterative(start)

        return c




