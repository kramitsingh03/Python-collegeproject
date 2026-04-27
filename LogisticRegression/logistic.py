import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix
iris_df = pd.read_csv("IRIS.csv")
X = iris_df.drop('species', axis=1)
y = iris_df['species']
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.5)
model = LogisticRegression(max_iter=1000)
model.fit(X_train , y_train)
y_pred = model.predict(X_test)
conf_matrix = confusion_matrix(y_test, y_pred)
accuracy = accuracy_score(y_test,y_pred)
print("Accuracy" , accuracy)
#
# plt.figure(figsize=(8, 6))
plt.imshow(conf_matrix, interpolation='nearest', cmap=plt.cm.Blues)
plt.title("Confusion Matrix")
plt.colorbar()
plt.xticks(range(len(iris_df['species'].unique())), iris_df['species'].unique())
plt.yticks(range(len(iris_df['species'].unique())), iris_df['species'].unique())
plt.ylabel('True label')
plt.xlabel('Predicted label')
plt.show()
plt.legend()
print('Confusion Matrix:')
print(confusion_matrix(y_test, y_pred))