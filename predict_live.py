import pandas as pd
import joblib

# Load your trained model
model = joblib.load("network_health_model.pkl")

# Example: New site/tower KPI input (replace with live data later)
new_data = pd.DataFrame([{
    "Signal_Strength": -92,
    "Throughput": 85,
    "Handover_Success": 88,
    "Call_Setup_Success": 94,
    "Drop_Call_Rate": 2.8
}])

prediction = model.predict(new_data)[0]
print(f"\n📡 Predicted Network Health Status: {prediction}")
