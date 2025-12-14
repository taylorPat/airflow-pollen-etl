from airflow.sdk import task
from ..models.schemas import PollenData
from ..models.db_model import PollenDbModel

@task
def transform_data(response: dict):
    pollen_data = PollenData(**response)
    transformed_data = []
    for pollen_date in pollen_data.measurements:
        for date in pollen_date.data:
            pollen_db_model = PollenDbModel(
                polle=pollen_date.polle,
                location=pollen_date.location,
                from_timestamp=date.from_timestamp,
                to_timestamp=date.to_timestamp,
                concentration=date.value    
            )
            transformed_data.append(pollen_db_model.model_dump())
    return transformed_data