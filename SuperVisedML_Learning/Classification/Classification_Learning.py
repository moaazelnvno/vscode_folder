import pandas as pd

data = pd.read_csv("Airline_Delay_Cause.csv")

data = data.dropna() #Remove NAN Values


print(data.columns) #Returns an Index of all column names


#------------------------------------------------------
#To Training in all types of 'carrier'
#------------------------------------------------------
# y = data['carrier'] #Set 'carrier' as the target variable (y)------- y = what i want to predicted later ('carrier')

# X = data[['arr_flights', 'arr_del15', 'carrier_ct', 'weather_ct', 'nas_ct',
#        'security_ct', 'late_aircraft_ct', 'arr_cancelled', 'arr_diverted',
#        'arr_delay', 'carrier_delay', 'weather_delay', 'nas_delay',
#        'security_delay', 'late_aircraft_delay']]  #X = alll Featurs Except (output (y) --- ['carrier])


# print(X.info()) #Write types of X columns
# print(y.info()) #Write types of y columns

# print(y.value_counts()) #Count occurrences of each target class.


print("#" * 60)



#------------------------------------------------------
#To Training in 'OO' , 'DL' types of 'carrier'
#------------------------------------------------------
Data = data[data['carrier'].isin(['OO' , 'DL'])] #Filter rows to keep only 'OO' and 'DL' carriers. #Keep rows where 'carrier' == 'OO' , 'DL'

print(Data['carrier'].value_counts())  



y = Data['carrier'] #Set 'carrier' as the target variable (y)------- y = what i want to predicted later ('carrier')

X = Data[['arr_flights', 'arr_del15', 'carrier_ct', 'weather_ct', 'nas_ct','security_ct', 'late_aircraft_ct', 'arr_cancelled', 'arr_diverted','arr_delay', 'carrier_delay', 'weather_delay', 'nas_delay'
,'security_delay', 'late_aircraft_delay']]  #X = alll Featurs Except (output (y) --- ['carrier])


print(X.info()) #Write types of X columns
print(y.info()) #Write types of y columns

print(y.value_counts()) #Count occurrences of each target class.



#----------------------------------------------------
#Splitting data
#----------------------------------------------------
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=44, shuffle =True)

# print('X_train shape is ' , X_train.shape)
# print('X_test shape is ' , X_test.shape)
# print('y_train shape is ' , y_train.shape)
# print('y_test shape is ' , y_test.shape)


#----------------------------------------------------
#Applying RandomForestClassifier Model 
#----------------------------------------------------
#1. import needed class
from sklearn.ensemble import RandomForestClassifier  


#2. customizing your  (Define your object)
RandomForestClassifierModel = RandomForestClassifier(criterion = 'gini',n_estimators=100,max_depth=2,random_state=33) 


#3. use your model for training (fit)
RandomForestClassifierModel.fit(X_train, y_train) 


#4. calculating Prediction
y_pred = RandomForestClassifierModel.predict(X_test)
print(y_pred)


#5. evaluation  #Precision  #Recall  #F1Score
from sklearn.metrics import classification_report

ClassificationReport = classification_report(y_test,y_pred)

print('Classification Report is : ', ClassificationReport )












