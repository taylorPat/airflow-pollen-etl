from airflow.providers.http.operators.http import HttpOperator

    
def _print_and_return(response):
    print(f"Request URL: {response.url}")
    print(f"Status: {response.status_code}")
    return response.json()

def load_pollen_data():
    # https://airflow.apache.org/docs/apache-airflow-providers-http/stable/_api/airflow/providers/http/operators/http/index.html
    # "to": "{{ dag_run.logical_date | int }}" or "{{ (dag_run.logical_date | int) * 1000 }}"
    http_operator = HttpOperator(
        task_id="Get_pollen_data",
        http_conn_id="POLLEN_API_URL",
        endpoint="/measurements",
        method="GET",
        data = {
            "from": "{{ (dag_run.logical_date.timestamp() | int) - (60*60*24) }}",
            "to": "{{ dag_run.logical_date.timestamp() | int }}",
            "locations": "DEFEUC",
        },
        log_response=False,
        response_filter=lambda response: _print_and_return(response),
    )
    return http_operator.output
