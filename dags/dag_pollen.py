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
    