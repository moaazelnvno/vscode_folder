# 1 . import needed class
# 2 . customizing your  (Define your object)
# 3 . use your model for training (fit)
# 4 . predict
# 5 . evaluation


#1
from sklearn.ensemble import RandomForestClassifier 
from sklearn.datasets import make_classification
import pandas as pd

X , y = make_classification(n_samples= 1000 , n_features= 4
                            ,n_informative = 2 , n_redundant= 0
                            , random_state= 0 , shuffle= False)

#2
clf = RandomForestClassifier(max_depth= 2 , random_state= 0)

#3
clf.fit(X , y)

#4 
print(clf.predict([[1 , 5 , 12 , 40]]))