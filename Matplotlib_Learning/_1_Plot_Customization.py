import matplotlib.pyplot as plt
import numpy as np



x = np.array([2023, 2024 , 2025 , 2026])
y1 = np.array([15, 25 , 30 , 20])
y2 = np.array([17 , 23 , 38 , 20])

line_style = dict(marker ="*"                    # . in cervies
                  , markersize = 15                # . in cervies
                  , markerfacecolor = "#2e4146"  # . in cervies
                  , markeredgecolor = "#ff0080"  # . in cervies
                  , linestyle = "dashed"           # . in lines         
                  , linewidth = 4  
                  , color = "#bcb41e" ) 

plt.plot(x , y1 , marker ="*"                    # . in cervies
               , markersize = 15                # . in cervies
               , markerfacecolor = "#1cd3fc"  # . in cervies
               , markeredgecolor = "#56cd16"  # . in cervies
               , linestyle = "dashed"           # . in lines         
               , linewidth = 4  
               , color = "#f54242" 
               )          # . in lines) 

plt.plot(x , y2 , **line_style)  #use formating variable

plt.show()