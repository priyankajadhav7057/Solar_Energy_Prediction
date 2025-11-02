# import os
# import pandas as pd
# import numpy as np
# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import RandomForestRegressor
# from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
# import joblib

# # ===== Paths =====
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# DATA_PATH = os.path.join(BASE_DIR, "merged_data.csv")
# MODEL_DIR = os.path.join(BASE_DIR, "models")
# os.makedirs(MODEL_DIR, exist_ok=True)

# # ===== Load Data =====
# print("🔹 Loading merged dataset...")
# df = pd.read_csv(DATA_PATH)

# # ===== Features and Target =====
# target = "DAILY_YIELD"
# features = [
#     "DC_POWER", "AC_POWER", "AMBIENT_TEMPERATURE",
#     "MODULE_TEMPERATURE", "IRRADIATION",
#     "year", "month", "day", "hour", "weekday"
# ]

# X = df[features]
# y = df[target]

# # ===== Train-Test Split =====
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# # ===== Model Training =====
# print("🔹 Training Random Forest model...")
# model = RandomForestRegressor(n_estimators=100, random_state=42)
# model.fit(X_train, y_train)

# # ===== Evaluation =====
# y_pred = model.predict(X_test)
# r2 = r2_score(y_test, y_pred)
# mae = mean_absolute_error(y_test, y_pred)
# mse = mean_squared_error(y_test, y_pred)

# print(f"✅ Training complete!")
# print(f"R2 Score: {r2:.3f}")
# print(f"MAE: {mae:.3f}")
# print(f"MSE: {mse:.3f}")

# # ===== Save Model =====
# MODEL_PATH = os.path.join(MODEL_DIR, "solar_yield_model.pkl")
# joblib.dump(model, MODEL_PATH)
# print(f"✅ Model saved to {MODEL_PATH}")




import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import joblib

# ===== Paths =====
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "merged_data.csv")
MODEL_DIR = os.path.join(BASE_DIR, "models")
os.makedirs(MODEL_DIR, exist_ok=True)

# ===== Load and Filter Data =====
print("🔹 Loading merged dataset...")
df = pd.read_csv(DATA_PATH)

# ✅ Keep only current (>= 2020) and future years
df = df[df['year'] >= 2020]
print(f"📅 Data filtered: using only {df['year'].min()} to {df['year'].max()}")

# ===== Features and Target =====
target = "DAILY_YIELD"
features = [
    "DC_POWER", "AC_POWER", "AMBIENT_TEMPERATURE",
    "MODULE_TEMPERATURE", "IRRADIATION",
    "year", "month", "day", "hour", "weekday"
]

X = df[features]
y = df[target]

# ===== Train-Test Split =====
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ===== Model Training =====
print("🔹 Training Random Forest model...")
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# ===== Evaluation =====
y_pred = model.predict(X_test)
r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)

print(f"✅ Training complete!")
print(f"R2 Score: {r2:.3f}")
print(f"MAE: {mae:.3f}")
print(f"MSE: {mse:.3f}")

# ===== Save Model =====
MODEL_PATH = os.path.join(MODEL_DIR, "solar_yield_model.pkl")
joblib.dump(model, MODEL_PATH)
print(f"✅ Model saved to {MODEL_PATH}")
