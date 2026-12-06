import pandas as pd

#Series = a pandas 1 - dimensional labeled array that can hold
#         any data type think of it like a single column in a spreadsheet 


data = [100 , 102 , 103]

series1 = pd.Series(data)

series2 = pd.Series(data , index = ["a","b","a"])

print(series1)
print(series2)


print(series1[series1>100])

print("#" * 60)

calories = {
    "Day 1" : 1750,
    "Day 2" : 2100,
    "Day 3" : 1700
}

calories_series = pd.Series(calories)
calories_series.loc["Day 2"] = 6000 #search by key
calories_series.iloc[0] = 3200 #search by index

print(calories_series)

print("#" * 60)