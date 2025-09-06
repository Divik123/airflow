from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def hello_world():
    print("Hello, Airflow!")

def initate_task2():
    print("Task 2 initiated!")

with DAG(
    dag_id="example_dag",
    start_date=datetime(2023, 1, 1),
    schedule="@daily",  # <-- updated
    catchup=False,
) as dag:
    
    
    task1 = PythonOperator(
        task_id="hello_task",
        python_callable=hello_world,
    )
    task2 = PythonOperator(
        task_id = "initiate_task2",
        python_callable=initate_task2,

    )

    task1 >> task2