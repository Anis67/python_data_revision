import pandas as pd
import seaborn as sns 
import matplotlib.pyplot as plt
import os

DATA_PATH = "../data"

sales = pd.read_csv("data\sales_clean.csv",sep = ",",parse_dates= ["date"])

titanic =pd.read_csv("data\\titanic_clean.csv")


# 1. CA total par catégorie et par région
ca_total = sales.groupby(["categorie","region"])["CA"].mean()

# 2. Top 5 des passagers les plus riches du Titanic (Fare le + élevé)
top5 = titanic.sort_values("Fare", ascending=False).head(5)
top5_bis = titanic.nlargest(5, "Fare")[["Name", "Fare", "Pclass"]]

# 3. Taux de survie par classe, sexe, et tranche d'âge (<18, 18-35, 36-60, >60)
bins = [0, 18, 35, 60, 120]
labels = ["<18", "18-35", "36-60", ">60"]

titanic["AgeGroup"] = pd.cut(titanic["Age"], bins=bins, labels=labels, right=True)

titanic["Survived"] = titanic["Survived"].astype(int)

result = (
    titanic.groupby(["Pclass", "Sex", "AgeGroup"])["Survived"]
           .mean()
           .reset_index()
           .rename(columns={"Survived": "Taux_survie"})
)

# 4. Corrélation entre prix du ticket et âge

corr = titanic["Fare"].corr(titanic['Age'])

# Visualisation 
plt.figure(figsize=(8,6))
sns.boxplot(data=titanic, x="AgeGroup", y="Fare")
plt.title("Distribution des prix du ticket par tranche d'âge")
plt.xlabel("Tranche d'âge")
plt.ylabel("Prix du ticket (Fare)")
plt.show()

# 5. Graphique : évolution mensuelle du CA 

# Regrouper par mois pour calculer le CA mensuel
monthly_ca = sales.groupby("mois")["CA"].sum().reset_index()

# Histogramme
plt.figure(figsize=(10,6))
sns.barplot(data=monthly_ca, x="mois", y="CA", palette="viridis")
plt.title("Évolution mensuelle du chiffre d'affaires en 2024")
plt.xlabel("Mois")
plt.ylabel("Chiffre d'affaires (CA)")
plt.xticks(rotation=0)
plt.show()
