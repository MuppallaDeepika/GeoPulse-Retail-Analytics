
import pandas as pd
import numpy as np

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

# 1. Load the GeoPulse dataset
df = pd.read_csv("data/geopulse_mobility.csv")

df["visit_timestamp"] = pd.to_datetime(df["visit_timestamp"])
df["hour_timestamp"] = df["visit_timestamp"].dt.floor("h")

# 2. Count customer visits for each store and hour
hourly_data = (
    df.groupby(["store_name", "hour_timestamp"])
    .size()
    .reset_index(name="visits")
)

# Include hours with zero visits
stores = sorted(df["store_name"].unique())

hours = pd.date_range(
    start=hourly_data["hour_timestamp"].min(),
    end=hourly_data["hour_timestamp"].max(),
    freq="h"
)

complete_index = pd.MultiIndex.from_product(
    [stores, hours],
    names=["store_name", "hour_timestamp"]
)

hourly_data = (
    hourly_data.set_index(["store_name", "hour_timestamp"])
    .reindex(complete_index, fill_value=0)
    .reset_index()
)

# 3. Create time-based features
def create_features(data):
    result = data.copy()

    result["hour"] = result["hour_timestamp"].dt.hour
    result["day_of_week"] = result["hour_timestamp"].dt.dayofweek
    result["is_weekend"] = (
        result["day_of_week"] >= 5
    ).astype(int)

    result = pd.get_dummies(
        result,
        columns=["store_name"],
        dtype=int
    )

    return result


model_data = create_features(hourly_data)

# 4. Split data chronologically
latest_date = hourly_data["hour_timestamp"].max()
cutoff_date = latest_date - pd.Timedelta(days=7)

train_mask = hourly_data["hour_timestamp"] < cutoff_date
test_mask = hourly_data["hour_timestamp"] >= cutoff_date

feature_columns = [
    col for col in model_data.columns
    if col not in ["hour_timestamp", "visits"]
]

X_train = model_data.loc[train_mask, feature_columns]
y_train = model_data.loc[train_mask, "visits"]

X_test = model_data.loc[test_mask, feature_columns]
y_test = model_data.loc[test_mask, "visits"]

if len(X_train) == 0 or len(X_test) == 0:
    raise ValueError("Not enough historical data for training and testing.")

# 5. Train the Random Forest model
model = RandomForestRegressor(
    n_estimators=200,
    random_state=42,
    min_samples_leaf=2,
    n_jobs=-1
)

model.fit(X_train, y_train)
# 6. Evaluate the model
predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

# Save actual and predicted test results
evaluation_data = hourly_data.loc[
    test_mask,
    ["store_name", "hour_timestamp", "visits"]
].copy()

evaluation_data["predicted_visits"] = predictions.round(2)

evaluation_data.to_csv(
    "data/model_evaluation.csv",
    index=False
)

print("\n========== MODEL PERFORMANCE ==========")
print("Mean Absolute Error (MAE):", round(mae, 2))
print("Root Mean Squared Error (RMSE):", round(rmse, 2))
print("Evaluation records:", len(evaluation_data))
print("Evaluation results saved successfully!")

print("\n========== GEOPULSE AI FOOTFALL PREDICTION ==========")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("Test MAE:", round(mae, 2), "visits per store-hour")
print("STEP 1: Starting future predictions...", flush=True)

# 7. Predict the next 24 hours
next_day = latest_date.normalize() + pd.Timedelta(days=1)

future_hours = pd.date_range(
    start=next_day,
    periods=24,
    freq="h"
)

future_data = pd.DataFrame([
    {
        "store_name": store,
        "hour_timestamp": hour
    }
    for store in stores
    for hour in future_hours
])

future_features = create_features(future_data)

X_future = future_features.reindex(
    columns=feature_columns,
    fill_value=0
)
future_data["predicted_visits"] = np.maximum(
    0,
    model.predict(X_future)
).round(0).astype(int)

print("STEP 2: Future predictions completed!", flush=True)


# 8. Display predictions
print("\nPredicted customer visits for the next 24 hours:")

print(
    future_data[
        ["store_name", "hour_timestamp", "predicted_visits"]
    ].head(15).to_string(index=False)
)

# 9. Find the busiest predicted hour
busiest = future_data.loc[
    future_data["predicted_visits"].idxmax()
]

print("\nBusiest predicted store-hour:")
print("Store:", busiest["store_name"])
print("Time:", busiest["hour_timestamp"])
print("Predicted visits:", busiest["predicted_visits"])

# 10. Save predictions
future_data.to_csv(
    "data/footfall_predictions.csv",
    index=False
)

print("\nPredictions saved to data/footfall_predictions.csv")
