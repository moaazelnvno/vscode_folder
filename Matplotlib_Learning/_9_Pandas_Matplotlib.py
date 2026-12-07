import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv("../data.csv")

print(df["Type1"].value_counts())

type_count = df["Type1"].value_counts()

plt.bar(type_count.index , type_count.values)


plt.show()