import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import os
import matplotlib.pyplot as plt
import numpy as np
import psycopg2

# def insert_to_postgres(df):
#     conn = psycopg2.connect(
#         dbname="ml_data",
#         user="airflow",
#         password="airflow",
#         host="postgres",
#         port="5432"
#     )
#     cur = conn.cursor()

#     # Create table if it doesn't exist
#     cur.execute("""
#         CREATE TABLE IF NOT EXISTS predictions (
#             id SERIAL PRIMARY KEY,
#             feature1 FLOAT,
#             feature2 FLOAT,
#             feature3 FLOAT,
#             target FLOAT
#         )
#     """)

#     # Optional: Clear existing data to avoid duplicates
#     cur.execute("DELETE FROM predictions")

#     # Insert new rows
#     for _, row in df.iterrows():
#         cur.execute("""
#             INSERT INTO predictions (feature1, feature2, feature3, target)
#             VALUES (%s, %s, %s, %s)
#         """, (row['feature1'], row['feature2'], row['feature3'], row['target']))

#     conn.commit()
#     cur.close()
#     conn.close()
#     print("✅ Predictions inserted into PostgreSQL.")



def insert_to_postgres(df):
    print("🚀 Connecting to PostgreSQL...")

    conn = psycopg2.connect(
        dbname="ml_data",
        user="airflow",
        password="airflow",   # make sure this matches your docker-compose
        host="postgres",
        port="5432"
    )

    print("✅ Connected!")

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id SERIAL PRIMARY KEY,
            feature1 FLOAT,
            feature2 FLOAT,
            feature3 FLOAT,
            target FLOAT
        )
    """)

    print("🛠️ Table created (or already exists).")

    # Clear existing for clean test
    cur.execute("DELETE FROM predictions")
    print("🧹 Cleared old data.")

    # Now insert
    for _, row in df.iterrows():
        cur.execute("""
            INSERT INTO predictions (feature1, feature2, feature3, target)
            VALUES (%s, %s, %s, %s)
        """, (row['feature1'], row['feature2'], row['feature3'], row['target']))

    conn.commit()
    print("📥 Data committed.")

    cur.close()
    conn.close()
    print("🔚 Connection closed.")

def insert_metrics_to_postgres(r2, mae, rmse):
    print("📡 Inserting model metrics into PostgreSQL...")

    conn = psycopg2.connect(
        dbname="ml_data",
        user="airflow",
        password="airflow",
        host="postgres",
        port="5432"
    )
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS model_metrics (
            id SERIAL PRIMARY KEY,
            run_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            r2_score FLOAT,
            mae FLOAT,
            rmse FLOAT
        )
    """)
    cur.execute("""
        INSERT INTO model_metrics (r2_score, mae, rmse)
        VALUES (%s, %s, %s)
    """, (r2, mae, rmse))

    conn.commit()
    cur.close()
    conn.close()
    print("✅ Model metrics saved to PostgreSQL.")



def train_model():
    df = pd.read_csv('/opt/airflow/data/new_data.csv')

    train_df = df[df['target'].notnull()]
    predict_df = df[df['target'].isnull()]

    X_train = train_df[['feature1', 'feature2', 'feature3']]
    y_train = train_df['target']

    model = LinearRegression()
    model.fit(X_train, y_train)
    print("✅ Model trained on rows with target.")

    # Accuracy metrics
    y_pred_train = model.predict(X_train)
    r2 = r2_score(y_train, y_pred_train)
    mae = mean_absolute_error(y_train, y_pred_train)
    rmse = np.sqrt(mean_squared_error(y_train, y_pred_train))

    print(f"📊 R² Score: {r2:.4f}")
    print(f"📊 MAE: {mae:.2f}")
    print(f"📊 RMSE: {rmse:.2f}")

    insert_metrics_to_postgres(r2, mae, rmse)

    # Save metrics
    os.makedirs('/opt/airflow/model', exist_ok=True)
    with open("/opt/airflow/model/metrics.txt", "w") as f:
        f.write(f"R² Score: {r2:.4f}\n")
        f.write(f"MAE: {mae:.2f}\n")
        f.write(f"RMSE: {rmse:.2f}\n")

    # Predict missing target values
    if not predict_df.empty:
        X_predict = predict_df[['feature1', 'feature2', 'feature3']]
        predicted_targets = model.predict(X_predict)
        df.loc[df['target'].isnull(), 'target'] = predicted_targets
        df.to_csv('/opt/airflow/data/new_data.csv', index=False)
        print("✅ Missing targets predicted and saved to new_data.csv.")

    # Save trained model
    joblib.dump(model, '/opt/airflow/model/model.pkl')
    print("✅ Model saved to /opt/airflow/model/model.pkl")

    # Prediction for latest row
    last_row = df.iloc[-1]
    X_last = [[last_row['feature1'], last_row['feature2'], last_row['feature3']]]
    y_last_pred = model.predict(X_last)[0]
    print(f"🧠 Prediction for latest input: {X_last[0]} → {y_last_pred:.2f}")

    # Plot histogram
    plt.figure(figsize=(10, 5))
    plt.hist(df['target'], bins=15, color='skyblue', edgecolor='black')
    plt.title("Distribution of Target Values", fontsize=14)
    plt.xlabel("Target Value")
    plt.ylabel("Frequency")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("/opt/airflow/model/target_histogram.png")
    print("📊 Histogram saved.")

    # Plot prediction visualization
    plt.figure(figsize=(10, 6))
    plt.scatter(df['feature1'], df['target'], color='blue', label='All Data')
    plt.scatter(last_row['feature1'], y_last_pred, color='red', s=100, label='Last Prediction')
    plt.annotate(f"{y_last_pred:.2f}",
                 xy=(last_row['feature1'], y_last_pred),
                 xytext=(last_row['feature1'] + 100, y_last_pred + 10000),
                 arrowprops=dict(arrowstyle="->", color='black'),
                 fontsize=10)
    plt.title("Model View (feature1 vs target)", fontsize=14)
    plt.xlabel("Feature1")
    plt.ylabel("Target")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig("/opt/airflow/model/retrain_output.png")
    print("📈 Graph saved.")

    # ✅ INSERT predictions to PostgreSQL table
    insert_to_postgres(df)
  

# Uncomment below to run manually (e.g., for debugging outside Airflow)
if __name__ == "__main__":
    train_model()


