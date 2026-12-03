from sklearn.linear_model import LinearRegression
import pandas as pd

sales_df = pd.read_csv("advertising_sales.csv")

X = sales_df["radio"].values.reshape(-1, 1)
y = sales_df["sales"].values

reg = LinearRegression()
reg.fit(X, y)
predictions = reg.predict(X)
print(predictions[:5])