import pandas as pd

df = pd.read_csv("..\data.csv" , index_col = "Name") #set the index column to "Name"


#Selection by colums

print(df[["Height"]].to_string()) #selecting a single column

print("#" * 60)

print(df[["Weight", "Height"]].to_string())  #selecting multiple columns

print("#" * 60)

#Selection by rows
print(df.loc["Pikachu"].to_string())  

print(df.loc["Charizard" : "Blastoise" , ["Weight" , "Height"]].to_string())  #selecting multiple columns for a specific row

print("#" * 60)

pokemon = input("Enter pokemon name: ")

try:
    print(df.loc[pokemon])

except KeyError:
    print(f"Pokemon entered not found")


