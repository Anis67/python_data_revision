# PROJET : Gestionnaire de budget personnel
class Budget:
    def __init__(self):
        self.categories = {
            "salaire": 3000,
            "loyer": 1200,
            "nourriture": 400,
            "loisirs": 300,
            "epargne": 0
        }
    
    def ajouter_depense(self, categorie, montant):
        if categorie not in self.categories:
            print("Catégorie inconnue")
            return
        
        self.categories[categorie] += montant
        print("Le montant dépensé est :", montant)
    
    def analyser_budget(self):
        salaire = self.categories["salaire"]
        total_depenses = (
            self.categories["loyer"] + 
            self.categories["nourriture"] + 
            self.categories["loisirs"]
        )
        reste = salaire - total_depenses 

        print("Le loyer représente :", (self.categories["loyer"] / salaire) * 100, "% du salaire")

        if reste < 200:
            print("Faire attention")
        elif reste < 600:
            print("C'est bien")
        else:
            print("C'est très bien")

        return reste 


# Interface simple
def menu_budget():
    budget = Budget()
    while True:
        print("\n=== GESTION BUDGET ===")
        print("1. Ajouter dépense")
        print("2. Analyser")
        print("3. Quitter")
        
        choix = input("Choix : ")

        if choix == "1":
            categorie = input("Catégorie : ")
            montant = float(input("Montant : "))
            budget.ajouter_depense(categorie, montant)

        elif choix == "2":
            budget.analyser_budget()

        elif choix == "3":
            print("À bientôt")
            break

        else:
            print("Numéro inconnu")


if __name__ == "__main__":
    menu_budget()
