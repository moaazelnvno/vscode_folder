import matplotlib.pyplot as plt
import numpy as np

# Histogram = a Visual representation of th distribution of quantitative data.
#             they group values into bins (intervals)
#             and counts how many fall in each range.

scores = np.random.normal(loc = 80 , scale = 10 , size = 100) #Location of the center(median) = 80 , scale = standard diviation = 10 , number = 100

plt.hist(scores)

plt.show()