import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Step 1: Load dataset
df = pd.read_excel("taxi_demand_1000.xlsx")

# Step 2: Encode categorical columns
le_location = LabelEncoder()
le_rain = LabelEncoder()
le_weekday = LabelEncoder()

df["start_location"] = le_location.fit_transform(df["start_location"])
df["rain"] = le_rain.fit_transform(df["rain"])       # Yes=1, No=0
df["weekday"] = le_weekday.fit_transform(df["weekday"]) # Yes=1, No=0

# Step 3: Split data
X = df[["start_location", "distance_km", "rain", "weekday", "hour"]]
y = df["pickups_demand"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 4: Train model (Random Forest Regressor)
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Step 5: Evaluate
y_pred = model.predict(X_test)
print("Mean Absolute Error:", mean_absolute_error(y_test, y_pred))
print("R² Score:", r2_score(y_test, y_pred))

# Step 6: Try predicting manually
sample = pd.DataFrame({
    "start_location": [le_location.transform(["Central"])[0]],
    "distance_km": [12.5],
    "rain": [le_rain.transform(["No"])[0]],
    "weekday": [le_weekday.transform(["No"])[0]],  # Weekend
    "hour": [8]
})

predicted_demand = model.predict(sample)[0]
print("\nPredicted Demand for sample input:", round(predicted_demand, 2))
