import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import joblib
import numpy as np

# Step 1: Load your telecom KPI data
df = pd.read_csv("telecom_kpi_analysis.csv")

# Step 2: Select useful numeric features
# (We’ll exclude text columns like Location, Date, Issues, Recommendation)
X = df[[
    "Signal_Strength",
    "Throughput",
    "Handover_Success",
    "Call_Setup_Success",
    "Drop_Call_Rate"
]]

# Step 3: Create a 'label' (Network Health) if it doesn’t exist
# Rules can be refined later based on your real data patterns
if "label" not in df.columns:
    df["label"] = np.where(
        (df["Signal_Strength"] < -85) | (df["Drop_Call_Rate"] > 3), "FAILING",
        np.where(
            (df["Throughput"] < 100) | (df["Handover_Success"] < 90), "DEGRADED",
            "OK"
        )
    )

y = df["label"]

# Step 4: Split dataset for training/testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 5: Train Random Forest model
model = RandomForestClassifier(n_estimators=120, random_state=42)
model.fit(X_train, y_train)

# Step 6: Evaluate model
y_pred = model.predict(X_test)
print("\n🔍 Model Evaluation Results:")
print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))

# Step 7: Save trained model for later use
joblib.dump(model, "network_health_model.pkl")
print("\n✅ Model saved as network_health_model.pkl")
