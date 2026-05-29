from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.empty import EmptyOperator
from airflow.operators.python import PythonOperator

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

def print_hello():
    print("Hello from Airflow!")
    return "Task completed"

with DAG(
    dag_id='our_first_dag',
    default_args=default_args,
    description='Our first DAG running once',
    schedule='@once',
    start_date=datetime(2024, 6, 1),
    catchup=False,
    tags=['example'],
) as dag:

    start = EmptyOperator(task_id='start')

    hello_task = PythonOperator(
        task_id='print_hello',
        python_callable=print_hello,
    )

    end = EmptyOperator(task_id='end')

    start >> hello_task >> end