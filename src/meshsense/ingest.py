"""Réception des mesures — squelette.

Non implémenté : le projet est en conception.
"""


def parse_measurement(payload: bytes) -> dict:
    """Valide et normalise un message de capteur. Non implémenté."""
    raise NotImplementedError("Parsing non implémenté — projet en conception.")


def store_measurement(measurement: dict) -> None:
    """Enregistre une mesure horodatée. Non implémenté."""
    raise NotImplementedError("Stockage non implémenté — projet en conception.")
