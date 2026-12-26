"""Réglages de chaque ville et sauvegarde des scores.

Pour ajouter une ville : une entrée dans VILLES, sa liste dans stations/
et ses sons dans include/music/<ville>/.
"""
import json, os, random

from kivy.utils import platform


VILLES = {
    'strasbourg': {
        'nom': 'Strasbourg',
        'titre': 'Guess the station !',
        'logo': 'include/guess_the_station_transparent.png',
        'indice1': "Liste des lignes\nqui desservent la station",
        'indice1_vide': "Aucune ligne",
        'indice2': "Commune de la station",
        'indice2_champ': 'Ville',
        # un seul son par station : CODE.ogg
        'sons': ['{}.ogg'],
        'bonus_sans_son': True,
    },
    'luxembourg': {
        'nom': 'Luxembourg',
        'titre': 'Guess the station LU',
        'logo': 'include/guess_the_station_lu_transparent.png',
        'indice1': "Liste des lignes de bus AVL\nqui desservent la station",
        'indice1_vide': "Aucune ligne de bus",
        'indice2': "Section de la ligne",
        'indice2_champ': 'Etape',
        # une annonce par sens, tirée au hasard : CODE_01.ogg ou CODE_02.ogg
        'sons': ['{}_01.ogg', '{}_02.ogg'],
        'bonus_sans_son': False,
    },
}

_ville = 'strasbourg'


def choisir(ville):
    global _ville
    if ville not in VILLES:
        raise ValueError(ville)
    _ville = ville


def reglages():
    return VILLES[_ville]


def stations():
    with open('stations/' + _ville + '.json', encoding='utf8') as f:
        return json.load(f)


def sons(station):
    """Les sons disponibles pour une station (liste vide s'il n'y en a pas)."""
    chemins = ['include/music/' + _ville + '/' + modele.format(station['StopPointRef'])
               for modele in reglages()['sons']]
    return [c for c in chemins if os.path.exists(c)]


def choisir_son(station):
    disponibles = sons(station)
    return random.choice(disponibles) if disponibles else None


def _sauvegarde():
    # Sur Android, le dossier de l'application est effacé à chaque mise à jour :
    # les scores sont donc rangés à côté.
    if platform == 'android':
        from android.storage import app_storage_path
        dossier = os.path.join(app_storage_path(), 'scores')
    else:
        dossier = 'data'
    os.makedirs(dossier, exist_ok=True)
    return os.path.join(dossier, 'guess_' + _ville + '.json')


def charger():
    chemin = _sauvegarde()
    if not os.path.exists(chemin):
        return {'bestscore': 0, 'lastscore': 0}
    with open(chemin, encoding='utf8') as f:
        return json.load(f)


def sauver(data):
    with open(_sauvegarde(), 'w', encoding='utf8') as f:
        json.dump(data, f)
