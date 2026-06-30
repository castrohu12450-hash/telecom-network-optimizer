import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

# Load dataset
df = pd.read_csv('telecom_kpi_data.csv')

print("✅ Data loaded successfully!")
print(df.head())

# -------------------------------
# BASIC STATISTICS
# -------------------------------
print("\n📊 Basic Info:")
print(df.describe())

# Average performance per location
avg_by_location = df.groupby('Location')[['Signal_Strength', 'Throughput',
                                          'Handover_Success', 'Call_Setup_Success',
                                          'Drop_Call_Rate']].mean().reset_index()

print("\n📍Average KPIs per Location:")
print(avg_by_location)

# -------------------------------
# VISUALIZATION
# -------------------------------

# 1️⃣ Signal Strength per Location
fig1 = px.box(df, x='Location', y='Signal_Strength', color='Location',
              title='Signal Strength Distribution per Location')
fig1.show()

# 2️⃣ Throughput Comparison
fig2 = px.bar(avg_by_location, x='Location', y='Throughput',
              title='Average Throughput per Location', color='Location')
fig2.show()

# 3️⃣ Drop Call Rate per Location
fig3 = px.bar(avg_by_location, x='Location', y='Drop_Call_Rate',
              title='Average Drop Call Rate per Location', color='Location')
fig3.show()

# 4️⃣ Correlation Analysis
corr = df[['Signal_Strength', 'Throughput', 'Handover_Success', 'Call_Setup_Success', 'Drop_Call_Rate']].corr()
print("\n📈 Correlation Matrix:")
print(corr)

# Optional: heatmap (matplotlib)
plt.figure(figsize=(8, 6))
plt.imshow(corr, cmap='coolwarm', interpolation='none')
plt.colorbar(label='Correlation')
plt.xticks(range(len(corr)), corr.columns, rotation=45)
plt.yticks(range(len(corr)), corr.columns)
plt.title('KPI Correlation Heatmap')
plt.tight_layout()
plt.show()
