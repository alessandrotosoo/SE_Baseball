import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO
        self.G = nx.Graph()

    def annate_al_dropdown(self):
        dao = DAO()
        lista_annate = dao.get_annate()
        return lista_annate

    def squadre_alla_listview(self, anno):
        dao = DAO()
        lista_squadre = dao.get_squadre()
        self.anno_scelto=anno
        risultato = []
        for squadra in lista_squadre:
            if int(squadra.year) == int(anno):
                risultato.append(squadra)
        return risultato

    def crea_grafo(self):
        anno=self.anno_scelto
        dao = DAO()
        lista_squadre = dao.get_squadre()
        self.G.clear()

        for squadra1 in lista_squadre:
            if int(squadra1.year) != int(anno):
                continue
            for squadra2 in lista_squadre:
                if int(squadra2.year) != int(anno):
                    continue
                if squadra1 != squadra2:
                    self.G.add_edge(squadra1, squadra2, weight=(squadra1.salary + squadra2.salary))

    def get_nodes(self):
        print(f' print nodi model{self.G.nodes}')
        return self.G.nodes()

    def get_edges(self):
        print(self.G.edges)
        return self.G.edges