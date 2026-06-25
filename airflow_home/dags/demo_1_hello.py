"""
DEMO 1 — The simplest possible DAG: a single task.

Teaching points:
  - A DAG is just a Python file that Airflow discovers automatically.
  - A "task" is one unit of work.
  - schedule=None means it only runs when YOU click "Trigger" in the UI.
"""

from airflow.sdk import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime


def say_hello():
    print("Hello from Airflow! This is one task running.")


with DAG(
    dag_id="demo_1_hello",
    start_date=datetime(2026, 1, 1),
    schedule=None,        # manual trigger only — no automatic runs
    catchup=False,
    tags=["demo"],
) as dag:

    hello = PythonOperator(
        task_id="say_hello",
        python_callable=say_hello,
    )

    hello
