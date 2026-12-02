import yfinance as yf
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Step 1: Download Bitcoin data
btc_data = yf.download('BTC-USD', period='500d')

# Remove missing values
btc_data.dropna(inplace=True)

# Step 2: Define input and output variables
btc_data['Day_Index'] = np.arange(len(btc_data))
X = btc_data[['Day_Index']]
y = btc_data['Close']

# Step 3: Train the model
model = LinearRegression()
model.fit(X, y)

# Step 4: Predict closing prices
btc_data['Predicted_Close'] = model.predict(X)

# Step 5: Calculate residuals (errors)
btc_data['Residual'] = (
    btc_data['Close'].squeeze() - btc_data['Predicted_Close'].squeeze()
)

# Step 6: Calculate standard deviation
std_dev = np.std(btc_data['Residual'])

# Step 7: Calculate upper and lower bands
btc_data['Upper_Band'] = (
    btc_data['Predicted_Close'] + 2 * std_dev
)
btc_data['Lower_Band'] = (
    btc_data['Predicted_Close'] - 2 * std_dev
)

# Step 8: Plot actual prices and regression line
plt.figure(figsize=(14, 7))
plt.scatter(
    btc_data['Day_Index'], btc_data['Close'],
    color='blue', label='Actual Close Price'
)
plt.plot(
    btc_data['Day_Index'], btc_data['Predicted_Close'],
    color='red', label='Regression Line'
)

plt.xlabel('Day Index')
plt.ylabel('Close Price')
plt.title('Bitcoin Closing Price with Regression Line')
plt.legend()
plt.grid(True)
plt.show()