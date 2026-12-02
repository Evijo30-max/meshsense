# Spécifications — MeshSense

## Problème visé

Des capteurs dispersés qui communiquent par un réseau maillé n'ont pas de vue d'ensemble : on ne sait ni quelles mesures arrivent, ni quels nœuds ne répondent plus.

## Objectifs de la v0

1. Recevoir des mesures et vérifier leur format.
2. Les stocker avec horodatage et identifiant de nœud.
3. Afficher l'évolution par capteur.
4. Signaler un nœud qui n'a rien envoyé depuis un seuil défini.

## Non-objectifs (v0)

- envoyer des commandes aux capteurs ;
- mettre à jour le firmware à distance ;
- alerting multicanal.

## Questions ouvertes

- Quel transport retenir (MQTT sur passerelle, LoRaWAN, autre) ? Dépend du matériel disponible.
- Quelle précision d'horodatage est nécessaire pour comparer les séries ?
- Combien de nœuds la v0 doit-elle accepter ?
- Faut-il un stockage temporel dédié ou une base relationnelle suffit-elle ?

Ces points restent ouverts tant qu'aucun capteur n'a été testé.
