# Guess The Station

Ce code développé en Python Kivy est une application pour Androïd proposant un blind test des annonces sonores des trams de Strasbourg  


Remplasser le token et le lien URL dans service/update.py    
Attention, le fichier compressé avec les musiques n'est volontairement pas sur ce dépôt 


Installation

>apt install python3-venv python3-dev libssl-dev libffi-dev build-essential git zip unzip openjdk-17-jdk autoconf automake libtool pkg-config cmake gettext  
>apt-get install android-tools-adb  
>python3 -m venv .  
>source bin/activate  
>pip3 install --upgrade buildozer plyer kivy==2.3.2 oscpy kivymd==0.104.2 requests pillow mapview playsound

Pour executer sur pc, il faut utiliser le python du virtuel env  
> python3 main.py  
> ou bin/python3 main.py

Pour compiller l'apk et l'installer sur le téléphone  
>buildozer android debug deploy run  

Pour juste compiler l'apk dans bin  
>buildozer android debug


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

Pour le back  
>adb logcat --pid=$(adb shell pidof -s org.pm.pm:service_Update)
