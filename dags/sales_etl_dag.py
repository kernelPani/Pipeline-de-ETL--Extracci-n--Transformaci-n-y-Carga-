from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
import subprocess
import os

# Importamos las funciones de nuestros scripts
# Nota: En un entorno real de Airflow, estas rutas deben estar en el PYTHONPATH
from main import run_pipeline as run_extract_load
from scripts.export_viz import export_results

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2026, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

def run_dbt():
    # Ejecuta dbt run desde el directorio del proyecto
    project_dir = os.path.abspath('dbt_project')
    try:
        # Intentamos ejecutar dbt directamente
        result = subprocess.run(['dbt', 'run', '--project-dir', project_dir, '--profiles-dir', project_dir], 
                                capture_output=True, text=True, check=True)
        print(result.stdout)
    except Exception as e:
        print(f"Error running dbt: {e}")
        # Intento alternativo via python -m si fallara
        subprocess.run(['python', '-m', 'dbt', 'run', '--project-dir', project_dir, '--profiles-dir', project_dir], check=True)

with DAG(
    'sales_etl_pipeline',
    default_args=default_args,
    description='Pipeline ETL de Ventas con Polars, dbt y React Export',
    schedule_interval=timedelta(days=1),
    catchup=False,
) as dag:

    # 1. Extracción y Carga Inicial (Polars)
    extract_load_task = PythonOperator(
        task_id='extract_and_load_stg',
        python_callable=run_extract_load,
    )

    # 2. Transformaciones Analíticas (dbt)
    dbt_task = PythonOperator(
        task_id='dbt_transformations',
        python_callable=run_dbt,
    )

    # 3. Exportación para Dashboard
    export_task = PythonOperator(
        task_id='export_for_viz',
        python_callable=export_results,
    )

    extract_load_task >> dbt_task >> export_task
