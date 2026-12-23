import pandas as pd

pd.set_option('display.max_columns', None) #to show all columns when printed ##

data = pd.read_csv("Airline_Delay_Cause.csv")


print(data.isna().sum()) # To sum all values are (0 , none , NAN)

print("#" * 60)

data = data.dropna() # To remove all (0 , none , NAN)

print(data.isna().sum()) #sum be all 0 (was removed all zeros)

print("#" * 60)

print(data.info())

print("#" * 60)


data = data.drop(['carrier' , 'carrier_name' , 'airport' , 'airport_name'], axis = 1) #remove columns not important (string columns)----axis 1 = columns , axis 0 = rows 


#----------------------------------------------------
# Set X features and y outputs
#----------------------------------------------------
X = data.drop(['late_aircraft_ct'] , axis= 1)  # X = alll Featurs Except output (y)
y = data['late_aircraft_ct'] # y = what i want to predicted later ('late_aircraft_ct')

#----------------------------------------------------
# To split data 25% for testing (Code from ML Helper Programe)
#----------------------------------------------------
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=44, shuffle =True)

print('X_train shape is ' , X_train.shape) #75 % of data
print('y_train shape is ' , y_train.shape) #75 % of data
print('X_test shape is ' , X_test.shape)   #25 % of data
print('y_test shape is ' , y_test.shape)   #25 % of data

print("#" * 60)
#----------------------------------------------------
#Applying Linear Regression Model 
#----------------------------------------------------

# 1 - import libraries what we want
from sklearn.linear_model import LinearRegression

# 2 - define my objects
LinearRegressionModel = LinearRegression(fit_intercept=True,copy_X=True,n_jobs=-1)

# 3 - using model for training fit
LinearRegressionModel.fit(X_train, y_train)


# 4 - calculating Prediction
y_pred = LinearRegressionModel.predict(X_test)


# print(list(y_pred))
# list("#" * 60)
# print(list(y_test))
#compare y_pred with y_test to know efficienty of model

list("#" * 60)

# 5 - evaluation
from sklearn.metrics import mean_squared_error 
#Calculating Mean Squared Error
MSEValue = mean_squared_error(y_test, y_pred, multioutput='uniform_average') # it can be raw_values
print('Mean Squared Error Value is : ', MSEValue)














