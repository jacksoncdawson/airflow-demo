#!/usr/bin/env bash
#
# Use: ./start_demo.sh
# Then open http://localhost:8080  (username: admin)
# Press Ctrl+C in the running terminal window to stop.


set -euo pipefail
cd "$(dirname "$0")"

export AIRFLOW_HOME="$PWD/airflow_home"
export AIRFLOW__CORE__LOAD_EXAMPLES=False

# Put the venv on PATH so `airflow standalone` can find its own subprocesses.
export PATH="$PWD/.venv/bin:$PATH"

echo "────────────────────────────────────────────────────────────"
echo "  Airflow is starting up (this takes ~20-30 seconds)..."
echo "  UI:        http://localhost:8080"
echo "  Username:  admin"
echo "  Password:  see airflow_home/simple_auth_manager_passwords.json.generated"
echo "             (also printed in this terminal below)"
echo "────────────────────────────────────────────────────────────"

exec airflow standalone
