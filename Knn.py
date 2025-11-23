import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split

data = pd.read_csv("F:\Diploma ML\DataSets\KNN.csv")

print(data)
x = data.iloc[:,:-1].values

y = data.iloc[:,-1].values

print(f"X = {x}")
print(f"Y = {y}")

X_train,X_test,Y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=0)

from sklearn.neighbors import KNeighborsClassifier

clasifier = KNeighborsClassifier(n_neighbors=5,metric="minkowski", p=2)

clasifier.fit(X_train,Y_train)

y_pred = clasifier.predict(X_test)

from sklearn.metrics import ConfusionMatrixDisplay,confusion_matrix,accuracy_score
import matplotlib.pyplot as plt
cm =confusion_matrix(y_test,y_pred,labels=[0,1])

disp = ConfusionMatrixDisplay(confusion_matrix=cm,display_labels=['Yes','No'])
disp.plot()

plt.show()
print(accuracy_score(y_test,y_pred))