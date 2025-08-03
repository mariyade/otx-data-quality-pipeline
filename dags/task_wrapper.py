from tasks.pseudonymize import pseudonymize_data
from tasks.save_csv import save_csv

def pseudonymize_wrapper(**context):
    data = context["ti"].xcom_pull(task_ids="fetch_otx_data")
    result = pseudonymize_data(data)
    return result

def save_csv_wrapper(**context):
    data = context["ti"].xcom_pull(task_ids="pseudonymize_data")
    save_csv(data, "gx/uncommitted/data/otx_data.csv")
