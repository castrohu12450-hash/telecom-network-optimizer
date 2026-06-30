import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Generate sample telecom KPI data
num_cells = 50
num_days = 30

data = []
locations = ['Nairobi', 'Kisumu', 'Mombasa', 'Eldoret', 'Nakuru']

for i in range(num_cells):
    cell_id = f'C{i+1:03d}'
    location = random.choice(locations)
    start_date = datetime(2025, 9, 1)
    for day in range(num_days):
        date = start_date + timedelta(days=day)
        signal_strength = np.random.normal(-85, 8)          # dBm
        throughput = max(0.5, np.random.normal(5, 2))       # Mbps
        handover_success = np.random.normal(90, 5)          # %
        call_setup_success = np.random.normal(97, 2)        # %
        drop_call_rate = abs(np.random.normal(3, 2))        # %
        data.append([cell_id, location, date.date(), signal_strength, throughput,
                     handover_success, call_setup_success, drop_call_rate])

# Create DataFrame
df = pd.DataFrame(data, columns=[
    'Cell_ID', 'Location', 'Date', 'Signal_Strength', 'Throughput',
    'Handover_Success', 'Call_Setup_Success', 'Drop_Call_Rate'
])

# Save to CSV
df.to_csv('telecom_kpi_data.csv', index=False)
print("✅ Synthetic telecom dataset created: telecom_kpi_data.csv")
