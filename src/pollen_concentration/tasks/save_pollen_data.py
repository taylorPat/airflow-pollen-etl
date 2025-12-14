import json
from pathlib import Path
from airflow.sdk import task
from airflow.providers.postgres.hooks.postgres import PostgresHook

@task
def save_data_locally(transformed_data: list[dict]):
    Path("/opt/airflow/config/pollen.json").write_text(
        json.dumps(transformed_data, indent=4)
    )
            
@task
def save_data_db(transformed_data: list[dict]):
    hook = PostgresHook(postgres_conn_id="POSTGRES_POLLEN_DB", enable_log_db_messages=True)
    with hook.get_conn() as conn:
        with conn.cursor() as cur:
            rows = [(r["polle"], r["location"], r["from_timestamp"], r["to_timestamp"], r["concentration"]) for r in transformed_data]
            cur.executemany(
                """
                INSERT INTO pollen (polle, location, from_timestamp, to_timestamp, concentration)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (polle, location, from_timestamp, to_timestamp)
                DO UPDATE SET concentration = EXCLUDED.concentration;
                """, # The keyword EXCLUDED refers to the row you tried to insert.
                rows
            )
        conn.commit()  # commit once after all inserts