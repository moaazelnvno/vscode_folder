import pandas as pd


df = pd.read_csv("data.csv")

df = df.drop(columns=["Legendary"])


df["Type2"]  = df["Type2"].astype(bool)

df = df.drop_duplicates()

df["Name"] = df["Name"].str.lower()

df["Type2"] = df["Type2"].replace({"Poison" : "POISON"})


print(df.to_string())