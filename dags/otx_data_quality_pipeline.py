from airflow import DAG
from airflow.operators.python import PythonOperator
from tasks.fetch_otx import fetch_otx_data
from tasks.pseudonymize import pseudonymize_data
from tasks.save_csv import save_csv
from tasks.run_gx_validation import validate_data
from datetime import datetime

def pseudonymize_wrapper(**context):
    data = context["ti"].xcom_pull(task_ids="fetch_otx_data")
    result = pseudonymize_data(data)
    return result

def save_csv_wrapper(**context):
    data = context["ti"].xcom_pull(task_ids="pseudonymize_data")
    save_csv(data, "gx/uncommitted/data/otx_data.csv")

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2025, 8, 1),
    'retries': 1
}

dag = DAG(
    dag_id='otx_data_quality_pipeline',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False
)

fetch_task = PythonOperator(
    task_id='fetch_otx_data',
    python_callable=fetch_otx_data,
    dag=dag
)

pseudonymize_task = PythonOperator(
    task_id='pseudonymize_data',
    python_callable=pseudonymize_wrapper,
    provide_context=True,
    dag=dag
)

save_task = PythonOperator(
    task_id='save_to_csv',
    python_callable=save_csv_wrapper,
    provide_context=True,
    dag=dag
)

validate_task = PythonOperator(
    task_id='run_gx_validation',
    python_callable=validate_data,
    dag=dag
)

fetch_task >> pseudonymize_task >> save_task >> validate_task
