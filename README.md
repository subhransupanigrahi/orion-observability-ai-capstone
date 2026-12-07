# Orion Observability AI Capstone

**Warehouse telemetry analytics for anomaly detection and proactive incident prediction**

## Executive summary
Warehouse operations rely on WMS, integration, RF, messaging and batch services. Performance degradation can contribute to delayed transactions, growing queues, inventory synchronisation delays and service disruption. This capstone explores whether current telemetry can identify unusual behaviour and estimate whether a threshold-defined incident will occur in the next 15 minutes.

This project uses a reproducible **synthetic dataset** created for this learning exercise. It is not customer data, production telemetry or evidence of a validated operational prediction system.

## Business question
**Can current warehouse telemetry identify unusual operating conditions and predict a potential incident within the next 15 minutes?**

## Dataset and target
- **Records:** 7,997
- **Observation interval:** 5 minutes
- **Time range:** 2025-01-01 00:00 to 2025-01-28 18:40
- **Services:** WMS, Integration, Message Queue, RF Service and Batch
- **Features:** CPU utilisation, memory utilisation, response latency, error rate, queue depth and inventory synchronisation delay
- **Target:** `incident_within_15min` is 1 when a threshold-defined event occurs in one of the next three five-minute intervals.
- **Target balance:** 22.1% positive and 77.9% negative.

The incident target is a teaching construct generated from threshold rules applied to future telemetry. Results must not be interpreted as real-world warehouse prediction accuracy.

## Methodology
1. Exploratory analysis of distributions, target balance, data quality, correlations and telemetry patterns.
2. Feature engineering and chronological 80/20 train/test split.
3. Unsupervised anomaly detection with Isolation Forest.
4. Comparison of Logistic Regression, Decision Tree and Random Forest using time-series cross-validation.
5. GridSearchCV with TimeSeriesSplit for Logistic Regression and Random Forest.
6. Final evaluation on the untouched final chronological period.

## Results

### Baseline model comparison — chronological holdout

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Random Forest | 0.826 | 0.742 | 0.369 | 0.493 | 0.675 |
| Logistic Regression | 0.794 | 0.571 | 0.404 | 0.474 | 0.687 |
| Decision Tree | 0.734 | 0.427 | 0.473 | 0.449 | 0.648 |

### Tuned model results

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Random Forest | 0.826 | 0.735 | 0.372 | 0.494 | 0.663 |
| Logistic Regression | 0.794 | 0.572 | 0.402 | 0.472 | 0.687 |

Random Forest achieved the highest holdout F1 among the tuned candidates (0.494). Logistic Regression achieved a slightly higher ROC-AUC (0.687), showing that model choice depends on the operational objective and alert threshold. Random Forest recall was 0.372, meaning it missed a substantial share of positive synthetic target events. It should not be treated as a dependable early-warning control.

## Business interpretation
- A model alert should prompt investigation, not be treated as proof of an impending outage.
- Precision measures how many generated alerts correspond to a positive synthetic target; recall measures how many positive target events are detected.
- Low recall may be unacceptable for critical operational alerts.
- Alert thresholds should be agreed with operations teams based on the cost of missed incidents versus false alarms.

## Repository contents
- `notebooks/01_initial_eda.ipynb` — business framing and exploratory analysis
- `notebooks/02_data_preprocessing.ipynb` — cleaning, feature engineering and chronological split
- `notebooks/03_anomaly_detection.ipynb` — Isolation Forest anomaly detection
- `notebooks/04_model_comparison.ipynb` — model comparison and time-series cross-validation
- `notebooks/05_hyperparameter_tuning_and_final_evaluation.ipynb` — GridSearchCV and final evaluation
- `src/generate_synthetic_data.py` — reproducible dataset generator
- `reports/metrics/` — measured metric tables

## How to run
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/generate_synthetic_data.py
jupyter lab
```
Run notebooks 01 through 05 in numerical order from the repository root.

## Limitations and next steps
- Data are synthetic; no real warehouse or customer telemetry has been evaluated.
- The target is generated from fixed threshold rules in future intervals, not independently adjudicated incident records.
- The experiment does not establish generalisation across sites, service versions or seasons.
- Isolation Forest anomaly flags are not equivalent to incident predictions.
- Model recall is not sufficient for unattended operational decisions.

Recommended next steps are to obtain approved historical telemetry and incident records, validate event definitions with operations teams, test on separate sites and later time periods, calibrate alert thresholds, monitor data drift and establish governed model deployment and retraining.

**Project type:** Educational capstone prototype  
**Domain:** Warehouse operations, telemetry analytics and machine learning  
**Data classification:** Synthetic demonstration data only
