"""Recherche par mots-clés dans le catalogue : un index inversé (US-33)."""

from __future__ import annotations

from soukconnect.outils import mots_normalises, sans_accents
from soukconnect.produit import Produit

# Mots trop fréquents pour distinguer un produit d'un autre.
MOTS_IGNORES = frozenset(
    [
        "a",
        "au",
        "aux",
        "d",
        "de",
        "des",
        "du",
        "en",
        "et",
        "l",
        "la",
        "le",
        "les",
        "ou",
        "par",
        "pour",
        "un",
        "une",
    ]
)


class IndexTexte:
    """Un dictionnaire mot → ensemble de SKU : on ne parcourt jamais tout le catalogue."""

    def __init__(self) -> None:
        self._skus_par_mot: dict[str, set[str]] = {}
        self._produits: dict[str, Produit] = {}

    @staticmethod
    def _mots_utiles(texte: str) -> set[str]:
        return set(mots_normalises(texte)) - MOTS_IGNORES

    def indexer(self, produit: Produit) -> None:
        self._produits[produit.sku] = produit
        for mot in self._mots_utiles(produit.nom):
            self._skus_par_mot.setdefault(mot, set()).add(produit.sku)

    def rechercher(self, requete: str) -> list[Produit]:
        """Produits dont le nom contient TOUS les mots de la requête, triés par nom."""
        mots = self._mots_utiles(requete)
        if not mots:
            return []
        skus = set.intersection(*(self._skus_par_mot.get(mot, set()) for mot in mots))
        trouves = (self._produits[sku] for sku in skus)
        return sorted(trouves, key=lambda p: (sans_accents(p.nom).lower(), p.sku))
