import matplotlib.pyplot as plt
import numpy as np

# Bar chart = Circular chart divided into slices to show percentages of the total.
#             Good for visualizing distrubution among categories.

categories = ["Freshmen" , "Sophmores" , "Juniors" , "Seniors"]
values = np.array([300 , 250 , 275 , 225])
colors = ["red" , "yellow" , "blue" , "green"]

plt.pie(values  , labels=categories 
                , autopct="%1.1f"   #percentage
                , colors= colors    
                , explode=[0 , 0 , 0 , 0.3] #عشان اخليها تبعد عنهم شوية
                , shadow=True
                )   

plt.title("Moaaz College")

plt.show()