import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

#get the data and set x and y values
data = pd.read_csv("chirping.csv")
x = data["Temp"].values
y = data["Chirps"].values

#Use reshape to turn the x values into a 2D array
x = x.reshape(-1, 1)

#Create the model
model = LinearRegression().fit(x, y)

#Find the coefficient, bias, and r squared values. 
#Each should be a float and rounded to two decimal places. 
coef = round(float(model.coef_), 2)
intercept = round(float(model.intercept_), 2)
r_squared = model.score(x, y)
x_predict = 77
prediction = model.predict([[x_predict]])


'''
The following code creates the graph to visualize the data
'''
#sets the size of the graph
plt.figure(figsize=(5,4))

#creates a scatter plot and labels the axes
plt.scatter(x, y, c="purple")
plt.scatter(x_predict, prediction, c="blue")

plt.xlabel("Temperature ºF")
plt.ylabel("Chirps per Minute")
plt.title("Cricket Chirps by Temperature")
plt.plot(x, coef*x + intercept, c="r", label="Line of Best Fit")

plt.legend()
plt.show()