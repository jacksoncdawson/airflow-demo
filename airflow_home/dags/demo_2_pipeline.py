"""
DEMO 2 — A pipeline with dependencies: extract >> transform >> load.

This is the slide-9 ETL diagram, now as REAL code. Open the Graph view in the
UI and you'll see the exact same boxes-and-arrows.

Teaching points:
  - The ">>" operator sets task order (dependencies).
  - Airflow runs them left to right; "transform" never starts until "extract"
    succeeds, and "load" never starts until "transform" succeeds.
"""

from airflow.sdk import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime


def extract():
    print("Extracting yesterday's orders from the API & database...")


def transform():
    print("Cleaning, joining with product data, computing daily revenue...")


def load():
    print("Writing the modeled table into the warehouse...")


with DAG(
    dag_id="demo_2_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["demo"],
) as dag:

    extract_task = PythonOperator(task_id="extract", python_callable=extract)
    transform_task = PythonOperator(task_id="transform", python_callable=transform)
    load_task = PythonOperator(task_id="load", python_callable=load)

    extract_task >> transform_task >> load_task
