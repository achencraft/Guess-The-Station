from kivy.uix.image import Image
from kivy.uix.screenmanager import Screen

from kivymd.uix.button import MDRoundFlatButton
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.label import MDLabel

import villes


class ChoixScreen(Screen):

    def __init__(self, **kwargs):
        super(ChoixScreen, self).__init__(**kwargs)

        page = MDFloatLayout()
        page.add_widget(MDLabel(text='Guess the station !', halign='center', font_style='H4', pos_hint={"center_x": .5, "center_y": 0.9}))
        page.add_widget(MDLabel(text='Choisis ta ville', halign='center', font_style='H5', pos_hint={"center_x": .5, "center_y": 0.8}))

        pas = 0.7 / len(villes.VILLES)
        for i, (code, reglages) in enumerate(villes.VILLES.items()):
            milieu = 0.73 - pas * (i + 0.5)
            page.add_widget(Image(source=reglages['logo'], size_hint=(0.5, pas * 0.6), pos_hint={"center_x": .5, "center_y": milieu + pas * 0.12}))
            bouton = MDRoundFlatButton(text=reglages['nom'], font_size='20sp', pos_hint={"center_x": .5, "center_y": milieu - pas * 0.28})
            bouton.bind(on_release=lambda instance, code=code: self.choisir(code))
            page.add_widget(bouton)

        self.add_widget(page)

    def choisir(self, code):
        villes.choisir(code)
        self.manager.current = "home"
