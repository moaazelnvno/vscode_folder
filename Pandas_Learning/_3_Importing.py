import pandas as pd

df = pd.read_json(r"C:\Users\OMEN\OneDrive\Desktop\Vs code\data.json")

print(df)

print(df.to_string()) 
###############################################################################

df = pd.read_csv(r"C:\Users\OMEN\OneDrive\Desktop\Vs code\data.csv")

print(df)

print("#" * 60)

print(df.to_string())
