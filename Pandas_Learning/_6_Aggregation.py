import pandas as pd

# aggregate functions = Reduces a set of values into a single summary value
#                       used to summarize and analyze data
#                       often used with the groupby() function

df = pd.read_csv("../data.csv")

#Whole dataframe

print(df.mean(numeric_only=True))

print("#" * 60)

print(df.sum(numeric_only=True))

print("#" * 60)

print(df.min(numeric_only=True))

print(df.max(numeric_only=True))

print("#" * 60)

# Single column

print(df["Height"].mean(numeric_only=True))

print("#" * 60)

print(df["Height"].sum(numeric_only=True))

print("#" * 60)

print(df["Height"].min(numeric_only=True))

print(df["Height"].max(numeric_only=True))

print("#" * 60)

#Group by a column

group = df.groupby("Type1")
print(group["Height"].mean())
print(group["Height"].min())



