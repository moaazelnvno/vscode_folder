import matplotlib.pyplot as plt 
import numpy as np

# grid() = Helps make plots easier to read by adding 
#          refrence lines to the plot.


x = [1 , 2 ,3 , 4 , 5]
y = [5 , 10 , 15 , 20 , 25]


# عشان اظهر الشبكة علي الرسم البياني
plt.grid(axis='both',   #or (axis='y' horizontal lines) or (axis='x' vertical lines) 
         color='green',
         linestyle='--',
         linewidth=2)


plt.plot(x , y)



plt.show()