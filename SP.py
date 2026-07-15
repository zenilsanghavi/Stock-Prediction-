import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

stock_symbol = "RELIANCE.NS"

data = yf.download(stock_symbol, start="2020-01-01", end="2026-04-01")


print("\nFirst 5 rows of dataset:")
print(data.head())

print("\nLast 5 rows of dataset:")
print(data.tail())

print("\nDataset Date Range:")
print("Start:", data.index.min())
print("End:", data.index.max())

print("\nDataset Shape (rows, columns):")
print(data.shape)

X = data[['Open', 'High', 'Low', 'Volume']]
y = data['Close']   # fixed warning (1D array)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)

lr_model = LinearRegression()
lr_model.fit(X_train, y_train)

lr_predictions = lr_model.predict(X_test)


rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

rf_predictions = rf_model.predict(X_test)


latest_data = data[['Open','High','Low','Volume']].iloc[-1:]

next_day_prediction = lr_model.predict(latest_data)

next_day_prediction1 = rf_model.predict(latest_data)

print("\nPredicted Next Day Closing Price:")
print(next_day_prediction[0])


def evaluate_model(name, y_true, y_pred):

    print(f"\n{name} Performance:")

    mae = mean_absolute_error(y_true, y_pred)
    mse = mean_squared_error(y_true, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_true, y_pred)

    print("MAE:", mae)
    print("MSE:", mse)
    print("RMSE:", rmse)
    print("R2 Score:", r2)

evaluate_model("Linear Regression", y_test, lr_predictions)
evaluate_model("Random Forest", y_test, rf_predictions)

plt.figure(figsize=(14,7))

plt.plot(y_test.index, y_test, label="Actual Closing Price", linewidth=2)

plt.plot(y_test.index, lr_predictions, label="Linear Regression Prediction", linestyle="--")

plt.plot(y_test.index, rf_predictions, label="Random Forest Prediction", linestyle=":")

next_day_date = y_test.index[-1] + pd.Timedelta(days=1)
next_day_date1 = y_test.index[-1] + pd.Timedelta(days=1)

plt.scatter(next_day_date, next_day_prediction[0],
            color='red', s=120, label="Next Day Prediction acc. linear regression")
plt.scatter(next_day_date1, next_day_prediction1[0],
            color='blue', s=120, label="Next Day Prediction acc. random forest")

plt.title("Stock Price Prediction using Machine Learning", fontsize=16)
plt.xlabel("Date", fontsize=12)
plt.ylabel("Stock Price (INR)", fontsize=12)

plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()

plt.show()