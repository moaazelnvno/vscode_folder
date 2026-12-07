import matplotlib.pyplot as plt
import numpy as np



x = np.array([2023, 2024 , 2025 , 2026])
y1 = np.array([15, 25 , 30 , 20])
y2 = np.array([17 , 23 , 38 , 20])
y3 = np.array([13 , 15 , 20  , 30])


plt.title("This is a title of the graph" , fontsize = 20 
                                         , color = "red" 
                                         , fontweight = "bold"
                                         , family = "serif")

plt.xlabel("This is a x-axis label" , fontsize = 15
                                         , color = "blue")

plt.ylabel("This is a y-axis label" , fontsize = 15
                                         , color = "blue")


plt.plot(x , y1)
plt.plot(x , y2)
plt.plot(x , y3)


plt.tick_params(axis = "x" , length = 10 , width = 3 , color = "red") #عشان اعدل الارقام اللي علي x-axis
plt.tick_params(axis = "y" , length = 10 , width = 3 , color = "red") #عشان اعدل الارقام اللي علي y-axis
plt.tick_params(axis = "both" , length = 10 , width = 3 , color = "red") #عشان اعدل الارقام اللي علي x-axis و y-axis مع بعص


plt.xticks(x)  #الارقام اللي علي x-axis
plt.yticks(y1)  #الارقام اللي علي y-axis


plt.show()