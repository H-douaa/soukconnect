"""Alerte de stock bas : un abonné de l'événement « commande_payee » (US-32, Observer)."""

from __future__ import annotations

from dataclasses import dataclass

from soukconnect.commande import Commande
from soukconnect.produit import ProduitEnStock


@dataclass(frozen=True)
class Alerte:
    cooperative: str
    sku: str
    stock_restant: int


class AlerteStock:
    """Prévient la coopérative quand il reste moins de `seuil` unités d'un produit."""

    def __init__(self, seuil: int = 5):
        self._seuil = seuil
        self.alertes: list[Alerte] = []

    def sur_commande_payee(self, commande: Commande) -> None:
        for ligne in commande.lignes:
            produit = ligne.produit
            if not isinstance(produit, ProduitEnStock):
                continue  # sur mesure ou numérique : aucun stock à surveiller
            if produit.stock < self._seuil:
                cooperative = produit.cooperative.nom if produit.cooperative else "Sans coopérative"
                self.alertes.append(Alerte(cooperative, produit.sku, produit.stock))
