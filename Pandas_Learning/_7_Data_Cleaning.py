import pandas as pd

# Data cleaning = the process of fixing/removing
#                 incomplete, incorrect , or irrelevant data.
#                 ~75% of work done with pandas is data cleaning

df = pd.read_csv("../data.csv")


#1 . Drop irrelevant columns
df = df.drop(columns=["No"])
print("#" * 60)


#2 . Handle missing data
df = df.dropna(subset=["Type2"])   #dropna == drop not available values like type2 Non in df
df = df.fillna({"Type2" : "None"}) #fillna == fill not available values like type2 Non in df
print(df.to_string())
print("#" * 60)


#3 . Fix inconsistent values
df["Type1"] = df["Type1"].replace({"Grass" : "GRASS" })
print(df.to_string())
print("#" * 60)


#4 . Standardize text
df["Name"] = df["Name"].str.title()
print(df.to_string())
print("#" * 60)

#5 . Fix data types
df["Legendary"] = df["Legendary"].astype(bool)
print(df.to_string())
print("#" * 60)

#6 . Remove duplicate values
df = df.drop_duplicates()
print(df.to_string())
