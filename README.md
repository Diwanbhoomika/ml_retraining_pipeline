#  ML Retraining Pipeline

A modular and automated **Machine Learning Retraining Pipeline** designed to streamline model updates, performance evaluation, and deployment readiness.  
This project demonstrates how to **detect data drift, retrain models automatically, schedule workflows with Airflow, and visualize insights in Superset** — making it ideal for continuous learning systems in production.


##  Key Features

- **Automated Data Loading & Preprocessing**  
  Handles missing values, encoding, scaling, and data splits with version control.

- **Drift Detection & Retraining**  
  Monitors dataset changes and triggers retraining when drift thresholds are crossed.

- **Model Management**  
  Saves best models, version metadata, and supports retraining comparisons.

- **Airflow Orchestration**  
  Uses Apache Airflow DAGs to automate and schedule retraining, evaluation, and deployment workflows.

- **Evaluation & Reporting**  
  Generates reports on performance metrics (accuracy, F1, precision, recall) and logs them for audit.

- **Superset Dashboards**  
  Visualizes model metrics, data drift trends, and performance comparisons using Apache Superset.

- **Pipeline Modularity**  
  Each component — data ingestion, feature engineering, model training, and evaluation — is encapsulated and reusable.



##  Project Structure

```

ml_retraining_pipeline/
│
├── airflow_dags/              # Airflow DAGs for orchestration
├── superset_dashboards/       # SQL & chart configurations for visualizations
├── data/                      # Raw and processed datasets
├── models/                    # Stored trained model versions
├── src/
│   ├── data_loader.py         # Data loading and cleaning
│   ├── feature_engineering.py # Feature transformations
│   ├── model_trainer.py       # Model training and saving
│   ├── drift_detector.py      # Detects data distribution changes
│   ├── evaluator.py           # Model evaluation metrics
│   └── pipeline_runner.py     # Main orchestrator script
│
├── notebooks/                 # Experiments & analysis notebooks
├── requirements.txt           # Python dependencies
└── README.md                  # Documentation

````



##  Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/ml-retraining-pipeline.git
   cd ml-retraining-pipeline
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate     # On Mac/Linux
   venv\Scripts\activate        # On Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```
   
##  Tech Stack

| Layer                      | Technology                              | Purpose                                                 |
| :------------------------- | :-------------------------------------- | :------------------------------------------------------ |
| **Data Processing**        | `pandas`, `numpy`, `scikit-learn`       | Data cleaning, feature engineering, and model training  |
| **Pipeline Orchestration** | `Apache Airflow`                        | DAG-based scheduling and automation                     |
| **Model Evaluation**       | `scikit-learn`, `matplotlib`, `seaborn` | Metric computation and visualization                    |
| **Visualization**          | `Apache Superset`                       | Interactive dashboards for drift and performance trends |
| **Versioning & Storage**   | `joblib`, `pickle`, `JSON`              | Model persistence and configuration tracking            |
| **Environment**            | `Python 3.10+`                          | Base runtime environment                                |



##  Architecture Overview

```
             ┌─────────────────────┐
             │   Data Source(s)    │
             └─────────┬───────────┘
                       │
                [Airflow DAG Trigger]
                       │
        ┌──────────────┴──────────────┐
        │                             │
   Data Loader                  Drift Detector
        │                             │
        └──────────┬──────────────────┘
                   │
               Model Trainer
                   │
               Model Evaluator
                   │
          ┌────────┴──────────┐
          │                   │
     Save Best Model       Log Metrics
          │                   │
          └────────┬──────────┘
                   │
             Apache Superset
          (Interactive Dashboards)
```


##  Running the Pipeline

### Run via Airflow DAG

Place the DAG under your Airflow directory:

```bash
airflow dags list
airflow dags trigger ml_retraining_dag
```

### Run Locally (for testing)

```bash
python src/pipeline_runner.py
```

Or run specific components:

```bash
python src/data_loader.py
python src/model_trainer.py
python src/evaluator.py
```


##  Example Workflow

1. **Airflow DAG triggers retraining** based on schedule or new data detection.
2. **Data is loaded & preprocessed** automatically.
3. **Drift detection** determines if retraining is needed.
4. **New model is trained & evaluated**, results logged.
5. **Metrics and trends** appear in **Superset dashboards** for visualization.



## Example Metrics Logged

| Metric    | Previous | New  | Change |
| :-------- | :------- | :--- | :----- |
| Accuracy  | 0.87     | 0.91 | +4.6%  |
| F1 Score  | 0.85     | 0.90 | +5.8%  |
| Precision | 0.88     | 0.93 | +5.7%  |
| Recall    | 0.82     | 0.88 | +7.3%  |


## Logging & Versioning

All retraining runs are automatically logged:

* Model versioning via timestamped directories
* Performance metrics saved under `/results/`
* Model binaries stored under `/models/`




