# Architecture cible — MeshSense

Diagramme **cible**, non implémenté.

```mermaid
flowchart LR
  A[Nœuds capteurs] -->|maillage| B[Passerelle]
  B -->|MQTT| C[Récepteur MeshSense]
  C --> D[(Mesures)]
  D --> E[Tableau de bord]
  C --> F[Détection de nœud muet]
```

## Rôles

| Composant | Rôle | État |
| --- | --- | --- |
| Nœuds | mesurent et transmettent | non réalisé |
| Passerelle | fait le pont entre maillage et réseau IP | non réalisé |
| Récepteur | valide et enregistre les mesures | non implémenté |
| Tableau de bord | affiche les séries et les nœuds muets | non implémenté |

## Contrainte principale

Un message perdu ne doit pas bloquer la réception des suivants : le récepteur doit tolérer les trous et les doublons.
