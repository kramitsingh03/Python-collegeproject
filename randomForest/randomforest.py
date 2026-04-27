import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
import matplotlib.pyplot as plt
data = pd.read_csv('MELBOURNE_HOUSE_PRICES_LESS.csv')
data = data.dropna()
columns_to_exclude = ['Price', 'Suburb', 'Address', 'Type', 'Method', 'SellerG', 'Date',
'Regionname', 'CouncilArea', 'Postcode', 'Distance']
X = data.drop(columns=columns_to_exclude)
y = data['Price']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
random_forest = RandomForestRegressor()
random_forest.fit(X_train, y_train)
rf_pred = random_forest.predict(X_test)
rf_mse = mean_squared_error(y_test, rf_pred)
print('Random Forest MSE:', rf_mse)