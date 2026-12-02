# MeshSense

![statut](https://img.shields.io/badge/statut-en_conception-f59e0b)

> **Projet en conception.** Aucune mesure n'est collectée ni affichée : le dépôt contient le cadrage et un squelette.

## Objectif

Remonter les mesures de plusieurs capteurs répartis sur un réseau maillé vers un point unique, puis les visualiser dans le temps.

## Périmètre prévu (v0)

- recevoir des mesures envoyées par des capteurs ;
- les stocker avec leur horodatage et leur origine ;
- afficher les séries par capteur et repérer les capteurs muets.

Hors périmètre : pilotage des capteurs, mise à jour à distance, alerting.

## Ce qui existe aujourd'hui

- [x] cadrage et architecture cible dans `docs/`
- [ ] réception des mesures
- [ ] stockage
- [ ] tableau de bord
- [ ] détection des capteurs silencieux

Le module `src/meshsense/` ne contient que des signatures qui lèvent `NotImplementedError`.

## Stack envisagée

Capteurs sur microcontrôleur, transport MQTT, réception en Python, visualisation web. Le maillage lui-même (LoRa, Wi-Fi mesh, autre) n'est pas arrêté.

## Documentation

| Fichier | Contenu |
| --- | --- |
| `docs/specifications.md` | objectif, périmètre, questions ouvertes |
| `docs/architecture.md` | architecture cible (diagramme) |
| `docs/choix-techniques.md` | options envisagées et points à trancher |
| `docs/roadmap.md` | étapes prévues |
| `docs/plan-de-tests.md` | stratégie de test prévue |
| `CONTRIBUTING.md` | comment contribuer |

## Licence

Aucune licence n'est encore choisie.
