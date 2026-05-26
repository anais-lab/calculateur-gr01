def calculer_tva(prix_ht: float) -> float:
    return prix_ht * 1.20  # Taux de TVA de 20%
def calculer_pourboire(prix_total: float, pourcentage: float) -> float:
    return prix_total * (pourcentage / 100)

prix_ttc = calculer_tva(100)
print(f"Total TTC: {prix_ttc}")