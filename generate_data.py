
import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)

Path("data").mkdir(exist_ok=True, parents=True)

stores = [
    ("City Mall", "Shopping Mall", 17.3850, 78.4867),
    ("Fresh Mart", "Supermarket", 17.3900, 78.4900),
    ("Fashion Hub", "Fashion", 17.3800, 78.4800),
    ("Food Street", "Restaurant", 17.3880, 78.4780),
    ("Tech World", "Electronics", 17.3950, 78.4850)
]

records = []

for i in range(1200):
    store = stores[np.random.choice(
        len(stores), p=[0.30, 0.25, 0.15, 0.20, 0.10]
    )]

    date = (
        pd.Timestamp.now().normalize()
        - pd.Timedelta(days=np.random.randint(1, 31))
        + pd.Timedelta(
            hours=np.random.randint(9, 22),
            minutes=np.random.randint(0, 60)
        )
    )

    records.append({
        "customer_id": f"C{np.random.randint(1, 501):04d}",
        "store_name": store[0],
        "category": store[1],
        "latitude": store[2] + np.random.normal(0, 0.0007),
        "longitude": store[3] + np.random.normal(0, 0.0007),
        "visit_timestamp": date,
        "dwell_minutes": np.random.randint(5, 121)
    })

df = pd.DataFrame(records)

df.to_csv("data/geopulse_mobility.csv", index=False)

print("GeoPulse dataset created successfully!")
print("Total records:", len(df))
print(df.head())
