import pandas as pd

data = pd.read_csv("../Airline_Delay_Cause.csv")

print(data.info())

data = data.dropna()
data = data.drop(['year' , 'month' , 'airport_name' , 'carrier_name' , 'airport'],axis= 1 )



print(data.columns)

Data = data[data['carrier'].isin(['OO' , 'DL'])]

y = Data['carrier']
X = Data.drop(['carrier'],axis = 1)

print(y.shape)
print(X.shape)
# print(data.shape)

# print(data.info())
# print(data.isna().sum())




from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=44, shuffle =True)




from sklearn.ensemble import RandomForestClassifier,GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression,SGDClassifier
from sklearn.naive_bayes import GaussianNB,MultinomialNB,BernoulliNB
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis,QuadraticDiscriminantAnalysis
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import classification_report


GaussianNBModel = GaussianNB()
MultinomialNBModel = MultinomialNB(alpha=1.0)
BernoulliNBModel = BernoulliNB(alpha=1.0,binarize=1)
LogisticRegressionModel = LogisticRegression(penalty='l2',solver='sag',C=1.0,random_state=33)
SGDClassifierModel = SGDClassifier(loss="perceptron", eta0=1, learning_rate="constant", penalty=None)
RandomForestClassifierModel = RandomForestClassifier(criterion = 'gini',n_estimators=300,max_depth=7,random_state=33) 
GBCModel = GradientBoostingClassifier(n_estimators=100,max_depth=3,random_state=33) 
QDAModel = QuadraticDiscriminantAnalysis(tol=0.0001)
SVCModel = SVC(kernel= 'rbf',max_iter=100,C=1.0,gamma='auto')
DecisionTreeClassifierModel = DecisionTreeClassifier(criterion='gini',max_depth=3,random_state=33)
KNNClassifierModel = KNeighborsClassifier(n_neighbors= 5,weights ='uniform',algorithm='auto') 

#make all Classification Models in list to doing for loop
Models = [GaussianNBModel,KNNClassifierModel,MultinomialNBModel,
          BernoulliNBModel,LogisticRegressionModel,RandomForestClassifierModel,
          GBCModel]



ModelsScore = {}
for Model in Models : 

    print(f'for Model {str(Model).split("(")[0]}')

    Model.fit(X_train, y_train)

    y_pred = Model.predict(X_test)

    ClassificationReport = classification_report(y_test,y_pred)

    print('Classification Report is : \n', ClassificationReport )
   
    print(f'Precision value is  : {ClassificationReport.split()[19]}')

    print(f'Recall value is  : {ClassificationReport.split()[20]}')
    
    print(f'F1 Score value is  : {ClassificationReport.split()[21]}')
    
    ModelsScore[str(Model).split("(")[0]] = [ClassificationReport.split()[19],
                                             ClassificationReport.split()[20],ClassificationReport.split()[21]]
    print('=================================================')    

