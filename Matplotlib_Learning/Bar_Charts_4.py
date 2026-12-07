import matplotlib.pyplot as plt
import numpy as np

#Bar Chart = compare categories of data by representing each category with a bar

catagories =  np.array(["Grains" , "Vegetables" , "Fruits" , "Dairy" , "Sweets" , "Protein"])
values = np.array([4 , 3 , 2 , 5 ,3 ,1])

plt.bar(catagories, values , color='blue') #x axis = catagories , y axis = values

plt.title("Bar Chart") #title of the chart
plt.xlabel("Catagories") #x axis label  
plt.ylabel("Values") #y axis label

plt.show()