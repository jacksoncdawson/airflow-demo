"""
DEMO 3 — A realistic mini-ETL with data passing, retries, and a flaky task.

Teaching points:
  - A task's RETURN VALUE is automatically saved to XCom; downstream tasks
    pull it with ti.xcom_pull(...). That's how tasks pass data.
  - "validate" is FLAKY: it fails on its first attempt, so Airflow waits and
    RETRIES it automatically (watch it go orange "up_for_retry", then green).
  - Because tasks have retries=2, one hiccup doesn't kill the pipeline.

Optional live moment (failure blocks downstream):
  Uncomment the HARD-FAIL line in validate() to make it fail every time.
  Trigger again -> validate goes RED after exhausting retries, and transform &
  load never run. Then "Clear" the task in the UI to re-run just that task.
"""

from airflow.sdk import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime, timedelta


def extract(**context):
    row_count = 1000                       # pretend we pulled 1,000 orders
    print(f"Extracted {row_count} orders.")
    return row_count                       # <-- return value goes to XCom


def validate(**context):
    ti = context["ti"]
    row_count = ti.xcom_pull(task_ids="extract")   # read XCom from 'extract'
    print(f"Validating {row_count} rows (attempt {ti.try_number})...")

    # Simulate a FLAKY source: fail on the first attempt, pass on the retry.
    if ti.try_number < 2:
        raise ValueError("Source not ready yet — Airflow will retry.")

    print("Validation passed.")
    return row_count


def transform(**context):
    ti = context["ti"]
    row_count = ti.xcom_pull(task_ids="validate")
    revenue = row_count * 42               # pretend $42 average order value
    print(f"Computed daily revenue: ${revenue:,}")
    return revenue


def load(**context):
    ti = context["ti"]
    revenue = ti.xcom_pull(task_ids="transform")
    print(f"Loaded daily_revenue=${revenue:,} into the warehouse. Done!")


with DAG(
    dag_id="demo_3_retry_fail",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    default_args={
        "retries": 2,
        "retry_delay": timedelta(seconds=5),
    },
    tags=["demo"],
) as dag:

    extract_task = PythonOperator(task_id="extract", python_callable=extract)
    validate_task = PythonOperator(task_id="validate", python_callable=validate)
    transform_task = PythonOperator(task_id="transform", python_callable=transform)
    load_task = PythonOperator(task_id="load", python_callable=load)

    extract_task >> validate_task >> transform_task >> load_task
