# Guess The Station

Ce code développé en Python Kivy est une application pour Androïd proposant un blind test des annonces sonores des trams de Strasbourg et de Luxembourg  


Au lancement, on choisit la ville : Strasbourg (CTS) ou Luxembourg (Luxtram). Chaque ville a ses propres scores.  

Attention, les sons ne sont volontairement pas sur ce dépôt (droits d'auteur). Il faut les ajouter avant de compiler :  
- `include/music/strasbourg/CODE.ogg`  
- `include/music/luxembourg/CODE_01.ogg` et `CODE_02.ogg` (une annonce par sens, une seule suffit)  

`CODE` est le `StopPointRef` de la station dans `stations/<ville>.json`. Une station sans son reste jouable.  

Ajouter une ville : une entrée dans `villes.py`, sa liste dans `stations/<ville>.json` et ses sons dans `include/music/<ville>/`.  

Les listes de stations se modifient à la main.  

Sources : lignes de bus AVL d'après les horaires officiels (data.public.lu), positions des arrêts © contributeurs OpenStreetMap.  


Installation

>apt install python3-venv python3-dev libssl-dev libffi-dev build-essential git zip unzip openjdk-17-jdk autoconf automake libtool pkg-config cmake gettext  
>apt-get install android-tools-adb  
>python3 -m venv .  
>source bin/activate  
>pip3 install --upgrade buildozer plyer kivy==2.3.2 kivymd==0.104.2 requests pillow mapview playsound

Pour executer sur pc, il faut utiliser le python du virtuel env  
> python3 main.py  
> ou bin/python3 main.py

Pour compiller l'apk et l'installer sur le téléphone  
>buildozer android debug deploy run  

Pour juste compiler l'apk dans bin  
>buildozer android debug

Si buildozer échoue en cherchant une version « rc » des build-tools, installer la 36.0.0 avec sdkmanager et mettre `android.skip_update = True` dans `buildozer.spec`.  


>deactivate



------------------------------------

Compatibilité Android  
L'apk est en 64 bits uniquement (arm64-v8a), cible Android 16 (API 36) et demande Android 7 (API 24) au minimum.  
Ne pas mettre à jour kivymd au-delà de 0.104.2 sans adapter les pages : les versions suivantes ne sont pas compatibles.

------------------------------------

DEBUG android  
Pour avoir les logs de l'app dans un terminal  

Brancher le téléphone en USB et activer le déboggage par USB  
>apt-get install android-tools-adb  
>adb devices  

Pour le front  
>adb logcat --pid=$(adb shell pidof -s org.pm.pm)
