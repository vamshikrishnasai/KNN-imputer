import pandas as pd
import numpy as np
import json
from sklearn.impute import KNNImputer

# Load your JSON file
with open("packets_with_missing.json") as f:
    raw_data = json.load(f)

# Filter out None packets (completely missing)
valid_packets = [pkt for pkt in raw_data if pkt is not None]

# Flatten nested fields (axis, rotation)
flat_data = []
for pkt in valid_packets:
    flat_data.append({
        "id": pkt.get("id"),
        "langitude": pkt.get("langitude"),
        "longitude": pkt.get("longitude"),
        "temperature": pkt.get("temperature"),
        "pressure": pkt.get("pressure"),
        "ct": pkt.get("ct"),
        "ppm": pkt.get("ppm"),
        "altitude": pkt.get("altitude"),
        "axis_x": pkt["axis"].get("x") if pkt.get("axis") else None,
        "axis_y": pkt["axis"].get("y") if pkt.get("axis") else None,
        "axis_z": pkt["axis"].get("z") if pkt.get("axis") else None,
        "acc_x": pkt["rotation"].get("acc_x") if pkt.get("rotation") else None,
        "acc_y": pkt["rotation"].get("acc_y") if pkt.get("rotation") else None,
        "acc_z": pkt["rotation"].get("acc_z") if pkt.get("rotation") else None,
    })

# Convert to DataFrame
df = pd.DataFrame(flat_data)

# Drop 'id' for imputation (optional: keep it to match later)
ids = df['id']
features = df.drop(columns=['id'])

# Apply KNN Imputer
imputer = KNNImputer(n_neighbors=3)
imputed_features = imputer.fit_transform(features)

# Convert back to DataFrame
imputed_df = pd.DataFrame(imputed_features, columns=features.columns)
imputed_df['id'] = ids  # Restore ID

# Show few rows
print(imputed_df.head())

# Optionally save the imputed data
imputed_df.to_json("imputed_packets.json", orient="records", indent=2)

print("✅ Missing values imputed and saved to 'imputed_packets.json'")
