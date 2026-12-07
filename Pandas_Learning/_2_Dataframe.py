import pandas as pd

# DataFrame = A tabular data structure with rows and columns (2 Dimensional)
#             Similar to an Excel spreadsheet

data = {
    "Name" : ["Spongebob" , "Patrick" , "Squidward"],
    "Age" : [30 , 35 , 50]
}
#dataframe
df = pd.DataFrame(data , index = ["Employee 1" , "Employee 2" ,"Employee 3"])

print(df)

print("#" * 60)

print(df.iloc[0])  #search by index
print(df.loc["Employee 2"]) #search by key

print("#" * 60)

#add a new column to the dataframe
df["Job"] = ["Cook" , "N/A" , "Cashier"]

print(df)

print("#" * 60)

#add a new row to the dataframe
new_row = pd.DataFrame([{"Name" : "Sandy", "Age" : 28, "Job" : "Assistant"}] , index = ["Employee 4"])
df = pd.concat([df, new_row])
print(df)