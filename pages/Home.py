from kivy.uix.screenmanager import Screen
from kivy.utils import platform
from kivy.uix.image import Image

import random

from kivymd.uix.label import MDLabel
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDRoundFlatButton

import villes


class HomeScreen(Screen):

    def __init__(self,**kwargs):
        super(HomeScreen, self).__init__(**kwargs)
        self.creer_home_page()
        self.add_widget(self.home)


    def creer_home_page(self):
        self.home = MDFloatLayout()
        self.logo = Image(size_hint_x=0.4 if platform == 'android' else 0.2,pos_hint={"center_x": .5, "center_y": 0.8})
        self.titre = MDLabel(halign='center',font_style='H2')
        play = MDRoundFlatButton(text='JOUER',pos_hint={"center_x": .5, "center_y": 0.15})
        play.bind(on_release = self.start)
        changer = MDRoundFlatButton(text='Changer de ville',pos_hint={"center_x": .5, "center_y": 0.07})
        changer.bind(on_release = self.changer_ville)

        score = MDBoxLayout(pos_hint= {"center_x": .5, "center_y": 0.27})
        self.bestscore_label = MDLabel(halign='center',font_style='H5')
        self.lastscore_label = MDLabel(halign='center',font_style='H5')

        self.home.add_widget(self.logo)
        self.home.add_widget(self.titre)
        self.home.add_widget(play)
        self.home.add_widget(changer)
        score.add_widget(self.bestscore_label)
        score.add_widget(self.lastscore_label)
        self.home.add_widget(score)


    def on_pre_enter(self):
        self.data = villes.charger()
        self.logo.source = villes.reglages()['logo']
        self.titre.text = villes.reglages()['titre']
        self.bestscore_label.text = "Meilleur score\n"+str(self.data['bestscore'])
        self.lastscore_label.text = "Dernier score\n"+str(self.data['lastscore'])


    def changer_ville(self, instance):
        self.manager.current = "choix"


    def start(self, instance):
        self.data['selection'] = random.sample(villes.stations(), 5)
        self.data['tour'] = 1
        self.data['score_game'] = 0
        self.data['score_maxi_round'] = 100
        self.data['indice_round'] = 0
        villes.sauver(self.data)

        self.manager.current = "sound"
