# EXO 1 : Analyse de notes d'étudiants
def analyser_notes():
    notes = [12, 15, 8, 17, 9, 14, 16, 11]
    
    # Comptage des notes supérieures à 10
    sup_10 = 0
    for note in notes:
        if note > 10:
            sup_10 += 1

    # Statistiques
    moyenne = sum(notes) / len(notes)
    maxi = max(notes)
    mini = min(notes)

    print("Nombre de notes > 10 :", sup_10)
    print("Moyenne :", moyenne)
    print("Note max :", maxi)
    print("Note min :", mini)

    # Analyse individuelle
    for note in notes:
        if note > 15:
            print(note, ": Excellent")
        elif note > 10:
            print(note, ": Passable")
        else:
            print(note, ": Insuffisant")
    pass

# EXO 2 : Boucles imbriquées - Tableau de multiplication
def table_multiplication(n=12):
    for i in range(1, n + 1):        
        for j in range(1, n + 1):   
            print(i * j, end="\t")   
        print()     
    pass

# EXO 3 : Dictionnaire - Gestion stock
stock = {
    "pommes": 25,
    "bananes": 15,
    "oranges": 30,
    "poires": 20
}

def gerer_stock():
    stock['fraises'] = 20
    stock["bananes"] -= 5

    qte_10 = [fruit for fruit, qte in stock.items() if qte > 15]
    return qte_10

qte_10 = gerer_stock()

print(stock)
print(qte_10)


if __name__ == "__main__":
    analyser_notes()
    table_multiplication()
    gerer_stock()