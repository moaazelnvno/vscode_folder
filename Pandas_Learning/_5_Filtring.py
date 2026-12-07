import pandas as pd

df = pd.read_csv("../data.csv")

#Filtring = keeping the rows that match a conditon

tall_pokemon = df[df["Height"] >= 2]
print(tall_pokemon)

print("#" * 60)

heavy_pokemon = df[df["Weight"] > 100]
print(heavy_pokemon)

print("#" * 60)

legendary_pokemon = df[df["Legendary"] == 1]
print(legendary_pokemon)

print("#" * 60)

water_pokemon = df[(df["Type1"]=="Water") | (df["Type2"] == "Water")]
print(water_pokemon)

