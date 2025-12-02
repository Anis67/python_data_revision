import pandas as pd
import seaborn as sns 
import matplotlib.pyplot as plt
import os

DATA_PATH = "../data"

sales = pd.read_csv("data\sales_clean.csv",sep = ",",parse_dates= ["date"])

employees = pd.read_csv("data\employees.csv")

employees["region"] = employees["region"].str.replace("Î", "I", regex=False)
employees["region"] = employees["region"].str.replace("ï", "i", regex=False)

# 1. Merge sales + employees sur region pour avoir qui vend quoi

sales_employees = employees.merge(sales, how = "inner" , on = "region")

# 2. Performance par employé (CA total généré)

paf = sales_employees.groupby('name')["CA"].sum()


# 3. Département le plus rentable par région

dr = sales_employees.groupby(["region","department"])["CA"].sum()

# 4. Bonus : employé du mois toutes catégories confondues

sales_employees["month"] = sales_employees['date'].dt.month_name()
best = sales_employees.nlargest(1,"CA")[["name","month","CA"]]

# 5.Visualisation

sns.histplot(data = sales_employees, x = 'month' , y = 'CA')
plt.title(" CA par mois")
plt.xlabel("Mois")
plt.ylabel("Chiffre d'affaires")
plt.show()
