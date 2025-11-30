import os
from datetime import datetime

from cosmos import DbtDag, ProjectConfig, ProfileConfig, ExecutionConfig
from cosmos.profiles import SnowflakeUserPasswordProfileMapping

# --- Profile Config ---
profile_config = ProfileConfig(
    profile_name="default",
    target_name="dev",
    profile_mapping=SnowflakeUserPasswordProfileMapping(
        conn_id="snowflake_conn",
        profile_args={
            "database": "dbt_db",
            "schema": "dbt_schema"
        },
    ),
)

# --- DBT project path inside the container ---
DBT_PROJECT_PATH = "/usr/local/airflow/dags/dbt/data_pipeline"

# --- Main DAG ---
dbt_snowflake_dag = DbtDag(
    project_config=ProjectConfig(DBT_PROJECT_PATH),
    profile_config=profile_config,
    operator_args={
        "install_deps": True
    },
    execution_config=ExecutionConfig(
        dbt_executable_path="/home/astro/.local/bin/dbt"
    ),
    dag_id="dbt_dag",
    schedule_interval="@daily",
    start_date=datetime(2023, 9, 10),
    catchup=False,
)
