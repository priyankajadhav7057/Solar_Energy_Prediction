import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

# ======================
# 1️⃣ Load dataset
# ======================
df = pd.read_csv("C:\\Users\\vishnu Jadhav\\OneDrive\\Desktop\\solar-prediction\\extra\\merged_data.csv")

print("✅ Dataset loaded successfully!")

# ======================
# 2️⃣ Data Cleaning
# ======================
print("\nBefore Cleaning:")
print(f"Total Rows: {df.shape[0]}, Total Columns: {df.shape[1]}")

# Remove duplicates & nulls
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

print("\nAfter Cleaning:")
print(f"Total Rows: {df.shape[0]}, Total Columns: {df.shape[1]}")

# ======================
# 3️⃣ Display Top 10 Rows
# ======================
print("\nTop 10 Rows:")
print(df.head(10))

# ======================
# 4️⃣ Features & Target
# ======================
target = "DAILY_YIELD"
features = [
    "DC_POWER", "AC_POWER", "AMBIENT_TEMPERATURE",
    "MODULE_TEMPERATURE", "IRRADIATION",
    "year", "month", "day", "hour", "weekday"
]

X = df[features]
y = df[target]

# ======================
# 5️⃣ Train-Test Split
# ======================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ======================
# 6️⃣ Model Training
# ======================
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# ======================
# 7️⃣ Evaluation
# ======================
y_pred = model.predict(X_test)
r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)

print("\n📊 Model Evaluation:")
print(f"R² Score: {r2:.3f}")
print(f"MAE: {mae:.3f}")
print(f"MSE: {mse:.3f}")

# ======================
# 8️⃣ Graph 1 — Actual vs Predicted
# ======================
plt.figure(figsize=(8,6))
plt.scatter(y_test, y_pred, alpha=0.6, edgecolor='k')
plt.xlabel("Actual DAILY_YIELD")
plt.ylabel("Predicted DAILY_YIELD")
plt.title("Actual vs Predicted Solar Yield")
plt.grid(True)
plt.show()

# ======================
# 9️⃣ Graph 2 — Metrics Comparison
# ======================
metrics = ['R² Score', 'MAE', 'MSE']
values = [r2, mae, mse]

plt.figure(figsize=(8,5))
bars = plt.bar(metrics, values, color=['green', 'orange', 'red'])
plt.title("Model Evaluation Metrics")
plt.ylabel("Value")
plt.grid(axis='y')

# Add labels on bars
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, height, f'{height:.2f}',
             ha='center', va='bottom')

plt.show()
