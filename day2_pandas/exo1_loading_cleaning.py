import pandas as pd
import os

# Chemins
DATA_PATH = "../data"

sales = pd.read_csv("data\sales.csv",sep = ",",parse_dates= ["date"])

titanic =pd.read_csv("data\\titanic.csv")

employees = pd.read_csv("data\employees.csv")


# === TODO 3 : Nettoyage sales ===

# CA
sales["CA"] = sales["quantite"] * sales["prix_unitaire"]

# Dates
sales["annee"] = sales["date"].dt.year
sales["mois"] = sales["date"].dt.month

# Correction accent région
sales["region"] = sales["region"].str.replace("Î", "I", regex=False)
sales["region"] = sales["region"].str.replace("ï", "i", regex=False)




# === TODO 4 : Nettoyage titanic ===

# Age → médiane par classe + sexe
titanic["Age"] = titanic.groupby(["Pclass", "Sex"])["Age"].transform(
    lambda x: x.fillna(x.median())
)

# Embarked → mode 
titanic["Embarked"] = titanic["Embarked"].fillna(titanic["Embarked"].mode()[0])

# FamilySize
titanic["FamilySize"] = titanic["SibSp"] + titanic["Parch"] + 1

# IsAlone
titanic["IsAlone"] = (titanic["FamilySize"] == 1).astype(int)



#print(sales.head(5))
#print(titanic.head(5))

# Nettoyage employees

employees["region"] = employees["region"].str.replace("Î", "I", regex=False)
employees["region"] = employees["region"].str.replace("ï", "i", regex=False)


titanic.to_csv("titanic_clean.csv", index=False)
sales.to_csv("sales_clean.csv",index = False)
employees.to_csv("employees_clean.csv",index = False)






