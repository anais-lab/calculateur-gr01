def calculer_tva(prix_ht: float) -> float:
    tva = 0.20  # Taux de TVA de 20%
    prix_ttc = prix_ht * (1 + tva)
    return prix_ttc