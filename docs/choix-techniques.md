# Choix techniques — MeshSense

Choix **pressentis**, non validés.

## MQTT comme transport applicatif

- Modèle publication/abonnement adapté à plusieurs capteurs vers un récepteur.
- Clients disponibles sur microcontrôleur et en Python.

À vérifier : tenue de la connexion sur un lien maillé instable.

## Récepteur en Python

- Rapide à prototyper, bon écosystème de traitement de séries.

À trancher : bibliothèque de stockage temporel.

## Maillage : non arrêté

LoRa, Wi-Fi mesh ou autre : le choix dépend du matériel réellement disponible et de la portée nécessaire. Rien n'est décidé.

## Écarté pour l'instant

- Traitement en flux temps réel distribué : disproportionné pour la v0.
