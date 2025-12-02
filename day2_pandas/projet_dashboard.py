import pandas as pd
import seaborn as sns 
import matplotlib.pyplot as plt
import os

DATA_PATH = "../data"

sales = pd.read_csv("data\sales_clean.csv",sep = ",",parse_dates= ["date"])

titanic =pd.read_csv("data\\titanic_clean.csv")

employees = pd.read_csv("data\employees_clean.csv")

sales_employees = employees.merge(sales, how = "inner" , on = "region")



def dashboard():
    print("DASHBOARD DATA REVISION 2025")
    while True:
        print("\n1. CA par catégorie")
        print("2. Survie Titanic par âge/sexe")
        print("3. Top employés")
        print("4. Graphique CA mensuel")
        print("5. Quitter")


        if choix == 1:
            plt.figure(figsize=(10,6))
            sns.barplot(data=sales_employees, x="catégorie", y="CA", estimator="sum")
            plt.title("CA par catégorie")
            plt.xlabel("Catégorie")
            plt.ylabel("CA total")
            plt.show()

        
        elif choix == 2:
            titanic["Survived"] = titanic["Survived"].astype(int)

            plt.figure(figsize=(10,6))
            sns.barplot(data=titanic, x="Sex", y="Survived", hue="Pclass")
            plt.title("Taux de survie par sexe et classe")
            plt.xlabel("Sexe")
            plt.ylabel("Taux de survie")
            plt.show()

        
        elif choix == 3:
            top = sales_employees.groupby("name")["CA"].sum().sort_values(ascending=False).head(3)

            plt.figure(figsize=(10,6))
            sns.barplot(x=top.index, y=top.values)
            plt.title("Top 3 employés (CA)")
            plt.xlabel("Employé")
            plt.ylabel("CA total")
            plt.show()

        
        elif choix == 4:
            sales_employees["month"] = sales_employees["date"].dt.month_name()

            plt.figure(figsize=(10,6))
            sns.barplot(data=sales_employees, x="month", y="CA", estimator="sum")
            plt.xticks(rotation=45)
            plt.title("CA par mois")
            plt.xlabel("Mois")
            plt.ylabel("CA total")
            plt.show()

        
        elif choix == 5:
            print("Quitter")
            break

        else:
            print("❌ Choix invalide")
            




