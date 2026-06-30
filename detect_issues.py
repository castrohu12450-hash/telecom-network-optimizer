import pandas as pd

# Load the dataset
df = pd.read_csv('telecom_kpi_data.csv')

# Define thresholds
THRESHOLDS = {
    'Signal_Strength': -90,
    'Throughput': 3,
    'Handover_Success': 90,
    'Call_Setup_Success': 97,
    'Drop_Call_Rate': 3
}

def analyze_cell(row):
    issues = []
    # Check each KPI against threshold
    if row['Signal_Strength'] < THRESHOLDS['Signal_Strength']:
        issues.append("Weak Signal")
    if row['Throughput'] < THRESHOLDS['Throughput']:
        issues.append("Low Data Speed")
    if row['Handover_Success'] < THRESHOLDS['Handover_Success']:
        issues.append("Handover Failures")
    if row['Call_Setup_Success'] < THRESHOLDS['Call_Setup_Success']:
        issues.append("Call Setup Issues")
    if row['Drop_Call_Rate'] > THRESHOLDS['Drop_Call_Rate']:
        issues.append("High Drop Rate")
    
    # Generate recommendation based on issue type
    if "Weak Signal" in issues:
        rec = "Increase power, adjust antenna tilt, or add small cell."
    elif "Low Data Speed" in issues:
        rec = "Optimize bandwidth or check backhaul link."
    elif "Handover Failures" in issues:
        rec = "Recalibrate handover thresholds."
    elif "Call Setup Issues" in issues:
        rec = "Check call setup signaling parameters."
    elif "High Drop Rate" in issues:
        rec = "Inspect hardware or coverage holes."
    else:
        rec = "Performing well ✅"
    
    return pd.Series({'Issues': ', '.join(issues) if issues else 'None', 'Recommendation': rec})

# Apply the function to each row
df[['Issues', 'Recommendation']] = df.apply(analyze_cell, axis=1)

# Save results
df.to_csv('telecom_kpi_analysis.csv', index=False)
print("✅ Analysis complete! Results saved as telecom_kpi_analysis.csv")

# Show summary
problematic = df[df['Issues'] != 'None']
print(f"\n🚨 Total problem entries: {len(problematic)}")
print("\nSample problematic records:")
print(problematic.head(10))
