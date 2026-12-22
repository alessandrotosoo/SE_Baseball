import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model
        self.anno_scelto = None

    def handle_crea_grafo(self, e):
        """ Handler per gestire creazione del grafo """""
        # TODO

    def handle_dettagli(self, e):
        """ Handler per gestire i dettagli """""
        # TODO

    def handle_percorso(self, e):
        """ Handler per gestire il problema ricorsivo di ricerca del percorso """""
        # TODO

    """ Altri possibili metodi per gestire di dd_anno """""
    # TODO
    def riempi_dropdown_annate(self):
        lista_annate = self._model.annate_al_dropdown()
        for anno in lista_annate:
            self._view.dd_anno.options.append(ft.dropdown.Option(key = str(anno), text=anno))
        self._view.dd_anno.update()
        self.riempi_listview_squadre()
        print('riempimento dropdown finito')

    def read_dropdown_annate(self, e):
        print('entrata nella funzione')
        if e.control.value is None:
            self.anno_scelto = None
            print('anno non scelto')
            return
        self.anno_scelto = int(e.control.value)
        print(f'anno_scelto: {self.anno_scelto}')
        return self.anno_scelto

    def riempi_listview_squadre(self):
        print(self._view.dd_anno.value)
        lista_squadre = self._model.squadre_alla_listview(self.anno_scelto)
        self._view.txt_out_squadre.controls.clear()
        self._view.txt_out_squadre.controls.append(ft.Text(f'Numero squuadre: {len(lista_squadre)}'))
        for squadra in lista_squadre:
            self._view.txt_out_squadre.controls.append(ft.Text(f' {squadra.team_code} ({squadra.nome})'))
       # self._view.txt_out_squadre.controls.update()
