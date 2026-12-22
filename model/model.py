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
        risultato = []
        for squadra in lista_squadre:

            if squadra.year == anno:
                risultato.append(squadra)

        return risultato