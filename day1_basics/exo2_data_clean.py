ventes_brutes = [
    {"produit": "Laptop", "prix": 999.99, "quantite": 5, "client": "Alice"},
    {"produit": "Souris", "prix": 25.5, "quantite": 10},
    {"produit": "Clavier", "prix": "75", "quantite": 3, "client": "Bob"},
    {"produit": "Laptop", "prix": 899.99, "quantite": 2}
]

def nettoyer_ventes(ventes):
    ventes_nettoyees = []

    for vente in ventes:
        prix = float(vente['prix'])
        client = vente.get("client", "Anonyme")
        ca = prix * vente['quantite']

        ventes_nettoyees.append({
            'produit': vente['produit'],
            'prix': prix,
            'quantite': vente['quantite'],
            'client': client,
            'CA': ca
        })

    ventes_nettoyees.sort(key=lambda x: x['CA'], reverse=True)
    return ventes_nettoyees


def stats_ventes(ventes_nettoyees):
    dico = {}

    for vente in ventes_nettoyees:
        produit = vente["produit"]
        ca = vente["CA"]

        dico[produit] = dico.get(produit, 0) + ca

    return dico


# Test
if __name__ == "__main__":
    ventes_clean = nettoyer_ventes(ventes_brutes)
    print("VENTES NETTOYÉES:", ventes_clean)
    print("STATS:", stats_ventes(ventes_clean))
