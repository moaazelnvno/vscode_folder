import matplotlib.pyplot as plt
import numpy as np

# Scatter graph = Shows the relationship between two variables.
#                 Helps to identify a correlation (+ , - , None)
#                 Example : Study Hours vs. Test Scores

x1 = [0  , 1 , 1 , 2 , 3 ,4 ,5 ,6 ,7 ,7 ,8] #Hours study
y1 = [55 , 60 , 65 , 62 , 68 , 70 , 75 , 78 , 82 , 85 ,87] # Grades


x2 = [0  , 1 , 2 , 2 , 3 ,4 ,5 ,6 ,7 ,8 ,8] #Hours study
y2 = [50 , 58 , 65 , 70 , 72 , 78 , 83 , 88 , 92 , 95 ,97] # Grades


plt.scatter(x1 , y1 , 
            color = "skyblue" ,
            alpha= 0.9,
            s = 150,
            label ="Class A"
            )

plt.scatter(x2 , y2 , 
            color = "red" ,
            alpha= 0.9,
            s = 150,
            label ="Class B"
            )


plt.title("Correlation between hours study and grades")
plt.xlabel("Hours Study")
plt.ylabel("Grades")


plt.legend()

plt.show()
