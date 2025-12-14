"""
1. [x] Check out pollen API and get configuration
2. [x] Set up boilerplate code for dag
3. [x] Create task for getting pollen data
4. [x] Create task for transforming pollen data
5. [x] Create task for saving pollen data in /temp directory
6. [x] Setup postgres db and create pollen table
7. [x] Replace saving file in /temp directory with database persistence
8. [ ] Send an notification when succesful (on_success_callback)
9. [ ] Send an notification when error (on_failure_callback)
10. [ ] Use Assets API to immediatly react to changes inside the db table. Add a bool column for processed columns

Learnings:
- Data returned by an SimpleHttpOperator is accessed via ``.output``
- Data returned by a task can be directly accessed
- Data returned by one task is automatically transfered via XCom
- Instead of sending data between tasks rather save data in a filesystem and access the file in the next task
- Data returned by a task has to be serialized
- Use dynamic task mapping to run multiple tasks in parallel for different input parameters
- Set AIRFLOW__CORE__LOAD_EXAMPLES: "false" to not load example dags

- Use ds.logical_date inside operators to access the schedule date which makes backfilling of old data easy
- You can run backfills from the UI, terminal or define `catchup=True` in your dag definition
- PYTHONPATH: "${PYTHONPATH}:/opt/airflow/src" to x-airflow-common environment and ${AIRFLOW_PROJ_DIR:-.}/src:/opt/airflow/src to volumes in order to structure your code
- Everytime you build your image and rerun the container you have to create the connections for POLLEN_API_URL and POSTGRES_POLLEN_DB
- Create a .env file with AIRFLOW_UID=50000. This ensures consistent file ownership between your host system and the Docker containers.

"""
import datetime
from airflow.sdk import dag

from src.pollen_concentration.tasks import transform_data, save_data_db, load_pollen_data

@dag(
    dag_id="123",
    dag_display_name="ETL Pollen Data",
    description="An etl pipeline for pulling pollen data and saving it inside db.",
    schedule="48 20 * * *",
    start_date=datetime.datetime(year=2025, month=1, day=1),
    catchup=False,
    tags=["ETL", "API", "POSTGRESQL"]
)
def etl_pollen_data():
    """
    The data is provided by https://epin.lgl.bayern.de/schnittstelle via RestAPI.
    
    The pollen count data is fetched from https://epin.lgl.bayern.de/api/measurements.
    """    
    response_data = load_pollen_data()
    transformed_data = transform_data(response_data)
    save_data_db(transformed_data)
    
pollen_dag = etl_pollen_data()
    