# Apache Airflow — Hands-On Demo

A tiny, self-contained Apache Airflow 3 project for learning the basics — how data
pipelines are written in Python, run, and monitored — entirely on your laptop. No
cloud, no Docker.

## Prerequisites

- **Python 3.12** (Airflow 3.2.2 supports 3.9–3.12; these commands assume 3.12)
- macOS or Linux (on Windows, use WSL)

## Setup (one time)

From the repo root:

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install "apache-airflow==3.2.2" \
  --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-3.2.2/constraints-3.12.txt"
chmod +x start_demo.sh stop_demo.sh
```

## Run it

```bash
./start_demo.sh
```

Wait for **`Airflow is ready`** (~25 seconds), then open **http://localhost:8080**.

- **Username:** `admin`
- **Password:** printed in the terminal (also saved in
  `airflow_home/simple_auth_manager_passwords.json.generated`)

Leave that terminal running during the demo. Stop with **Ctrl+C** or `./stop_demo.sh`.

## The demo — three DAGs

All three live in `airflow_home/dags/`. Each is `schedule=None`, so it runs **only
when you click Trigger** in the UI. To run one: flip its toggle **on**, click the
**▶ Trigger** button, then click into the run to watch the tasks and read their logs.

**1. `demo_1_hello` — one task.**
The simplest possible DAG: a single Python task that prints a line. Run it, open the
task's **Logs**, find the message.
→ *A DAG is just a Python file Airflow discovers; a task is one unit of work.*

**2. `demo_2_pipeline` — dependencies.**
Three tasks wired together with `extract >> transform >> load`. Open the **Graph**
view to see them run in order.
→ *`>>` sets the order; each task waits for the one before it.*

**3. `demo_3_retry_fail` — passing data + retries.**
`extract` returns a value that later tasks read via **XCom**, and `validate` fails on
its first attempt on purpose. Watch it go orange (retrying), then green on its own.
→ *Tasks hand data to each other, and a failed task retries automatically.*
*(Optional: uncomment the `HARD FAIL` line in the file so `validate` fails for good —
downstream tasks never run, and you can re-run just the failed task from the UI.)*

## Reset (optional)

To wipe run history and start clean: stop Airflow, then delete
`airflow_home/airflow.db*` and `airflow_home/logs/`, and run `./start_demo.sh` again.
Everything regenerates (a **new** admin password is created). Your DAG files in
`airflow_home/dags/` are never touched.

## How it works

`start_demo.sh` points `AIRFLOW_HOME` at the local `airflow_home/` folder and runs
`airflow standalone`, which starts the whole stack on your machine: a **scheduler**
(decides what runs), a **dag-processor** (reads your `.py` files), an **api-server**
(the web UI), and a **triggerer** — all backed by a local SQLite database. Files you
drop in `airflow_home/dags/` are discovered automatically: save a file, and it shows
up in the UI.
