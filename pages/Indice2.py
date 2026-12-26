
from kivy.uix.screenmanager import Screen


from kivymd.uix.label import MDLabel
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.button import MDRoundFlatButton
from kivymd.uix.dropdownitem import MDDropDownItem
from kivymd.uix.menu import MDDropdownMenu




import villes


class Indice2Screen(Screen):



    def __init__(self,**kwargs):
        super(Indice2Screen, self).__init__(**kwargs)

        self.create_page()
        Screen.clear_widgets(self)
        Screen.add_widget(self,self.page)

        self.loaded = False


    def create_page(self):

        self.page = MDFloatLayout(width="50")
        self.titre = MDLabel(text=villes.reglages()['titre'],halign='center',font_style='H4',pos_hint={"center_x": .5, "center_y": 0.9})
        self.tour = MDLabel(text='',halign='center',font_style='H5',pos_hint={"center_x": .5, "center_y": 0.8})
        self.desc = MDLabel(text="",halign='center',pos_hint={"center_x": .5, "center_y": 0.65})

        self.ville = MDLabel(text="",halign='center',pos_hint={"center_x": .5, "center_y": 0.5},font_style='H4')
        
        indice = MDRoundFlatButton(text='Indice suivant',pos_hint={"center_x": .35, "center_y": 0.15})
        indice.bind(on_release = self.next_indice_callback)




        self.page.add_widget(self.titre)
        self.page.add_widget(self.tour)
        self.page.add_widget(self.desc)
        self.page.add_widget(self.ville)
        self.page.add_widget(indice)

    def next_indice_callback(self,instance):
        villes.sauver(self.data)
        self.manager.current = "indice3"

    def validation_callback(self,instance):
        saisie = self.answer.current_item
        tour = self.data['tour']
        self.data = villes.charger()
        if saisie == "Sélectionnez une réponse":
            self.desc.text = "Veuillez sélectionner une réponse"
            return
        if saisie == self.data['selection'][tour-1]['StopName']:
            villes.sauver(self.data)
            self.manager.current = "revelation"
        else:
            self.data['score_maxi_round'] = self.data['score_maxi_round'] - 5
            villes.sauver(self.data)
            self.desc.text = "Mauvaise réponse !\nRetente ta chance ou débloque un indice"

            if(self.data['score_maxi_round'] <= 0):
                villes.sauver(self.data)
                self.manager.current = "revelation"


    def on_pre_enter(self):
        self.titre.text = villes.reglages()['titre']

    def on_enter(self):

        self.desc.text = villes.reglages()['indice2']

        self.data = villes.charger()

        if(self.data['indice_round'] < 2):
            self.data['score_maxi_round'] = self.data['score_maxi_round'] - 15
            self.data['indice_round'] = 2
            villes.sauver(self.data)


        tour = self.data['tour']
        self.tour.text = "Tour "+str(tour)+"/5"
        ville = self.data['selection'][tour-1][villes.reglages()['indice2_champ']]

        self.ville.text = ""
        self.ville.text = self.ville.text+ville

        menu_items = [
            {
                "viewclass": "OneLineListItem",
                "text": f"{i['StopName']}",
                "on_release": lambda x=f"{i['StopName']}": self.set_item(x),
            } for i in self.data['propositions']
        ]
        menu_items.append({"viewclass":"OneLineListItem","text":"Sélectionnez une réponse"})

        if not self.loaded:



            self.answer = MDDropDownItem(pos_hint={"center_x": .5, "center_y": 0.3}, size_hint=(0.8,1),on_release = self.open_menu)
            self.menu = MDDropdownMenu(caller=self.answer,items=menu_items,position="center",width_mult=4, size_hint=(0.8,1))             
        

            valider = MDRoundFlatButton(text='Valider',pos_hint={"center_x": .65, "center_y": 0.15})
            valider.bind(on_release = self.validation_callback)

            self.page.add_widget(self.answer)
            self.page.add_widget(valider)

            self.loaded = True

        else:
            self.menu.items = menu_items

        self.answer.set_item("Sélectionnez une réponse")

    def open_menu(self, instance):
        self.menu.open()

    def set_item(self, text_item):
        self.answer.set_item(text_item)
        self.menu.dismiss()
