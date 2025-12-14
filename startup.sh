#!/bin/bash
echo "Custom startup script running!"

# Create connection for local PostgreSQL instance
airflow connections add 'postgres_pollen_db' \
    --conn-type 'postgres' \
    --conn-host 'db' \
    --conn-login 'db_user' \
    --conn-password 'db_pw' \
    --conn-schema 'db_pollen' \
    --conn-port '5433'

# Create REST API connection
airflow connections add 'pollen_api_url' \
    --conn-type 'http' \
    --conn-host 'https://epin.lgl.bayern.de/api'

# Finally, start the Airflow service passed as arguments
exec "$@"