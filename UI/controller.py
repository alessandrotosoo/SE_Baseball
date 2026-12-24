import flet as ft
from UI.view import View
from model.model import Model
from model.squadre import Squadre


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_crea_grafo(self, e):
        """ Handler per gestire creazione del grafo """""
        # TODO
        self._model.crea_grafo()


    def handle_dettagli(self, e):
        """ Handler per gestire i dettagli """""
        # TODO

    def handle_percorso(self, e):
        """ Handler per gestire il problema ricorsivo di ricerca del percorso """""
        # TODO

    """ Altri possibili metodi per gestire di dd_anno """""
    # TODO
    def riempi_dropdown_anno(self):
        lista = self._model.annate_al_dropdown()
        self._view.dd_anno.options.clear()
        for anno in lista:
            self._view.dd_anno.options.append(ft.dropdown.DropdownOption(key=anno, text=anno))
        self._view.dd_anno.update()

    def read_anno_scelto(self, e):
        anno_scelto = e.control.value
        self._view.txt_out_squadre.update()
        self._view.txt_out_squadre.controls.clear()
        lista = self._model.squadre_alla_listview(anno_scelto)
        self._view.txt_out_squadre.controls.append(ft.Text(f'Numero squadre: {len(lista)}'))
        for squadre in lista:
            self._view.txt_out_squadre.controls.append(ft.Text(f'{squadre.team_code} ({squadre.name})'))
        self._view.txt_out_squadre.update()

    def riempi_dropdown_dettagli(self):
        lista_nodi = self._model.get_nodes()
        print(lista_nodi)
        self._view.dd_squadra.options.clear()
        for nodo in lista_nodi:
            print(nodo)
            self._view.dd_squadra.options.append(ft.dropdown.DropdownOption(key=nodo.id, text=nodo.name))
        self._view.dd_squadra.update()


