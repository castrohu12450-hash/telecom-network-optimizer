# Telecom Network Optimizer

A comprehensive Python-based tool for monitoring, analyzing, and optimizing telecom network performance using real KPI data.

## 📌 Features

- **Data Generation**: Synthetic telecom KPI data for testing and simulation
- **Analysis & Visualization**: Signal strength, throughput, handover success, and drop call rate analysis
- **Issue Detection**: Identifies network issues (weak signal, low data speed, handover failures, etc.)
- **Machine Learning**: Predicts network health status using Random Forest classifier
- **Performance Reports**: Generates actionable recommendations for network optimization

## 🛠️ Technologies Used

- **Python** (pandas, numpy, matplotlib, plotly, scikit-learn, joblib)
- **Machine Learning** (Random Forest Classifier)
- **Data Analysis** (Statistical analysis, correlation matrices)
- **Visualization** (Box plots, bar charts, heatmaps)

## 📁 Project Structure

| File | Description |
|------|-------------|
| `generate_data.py` | Generates synthetic telecom KPI dataset |
| `analyze_data.py` | Visualizes KPIs and analyzes performance |
| `detect_issues.py` | Detects network issues and generates recommendations |
| `predict_health.py` | Trains ML model to predict network health |
| `predict_live.py` | Predicts health status for new data |
| `network_health_model.pkl` | Pre-trained Random Forest model |
| `telecom_kpi_data.csv` | Raw KPI dataset |
| `telecom_kpi_analysis.csv` | Analyzed dataset with issues and recommendations |

## 📊 Sample KPIs Analyzed

- Signal Strength (dBm)
- Throughput (Mbps)
- Handover Success Rate (%)
- Call Setup Success Rate (%)
- Drop Call Rate (%)

## 🚀 How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/castrohu12450-hash/telecom-network-optimizer.git
