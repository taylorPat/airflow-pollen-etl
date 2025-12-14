# Airflow Pollen Data ETL Project

## Overview

This project provides an **Apache Airflow** pipeline for extracting, transforming, and loading (ETL) pollen concentration data from a public API into a PostgreSQL database. The pipeline is fully containerized using Docker Compose for easy local development and reproducibility.

- **DAG:** [`dag_pollen.py`](dags/dag_pollen.py) orchestrates the ETL process.
- **Source Code:** All transformation and data logic is modularized in the `src` directory.

---

## Features

- **Automated ETL:** Fetches pollen data from [epin.lgl.bayern.de](https://epin.lgl.bayern.de/api/measurements), transforms it, and loads it into a PostgreSQL database.
- **Containerized:** Uses Docker Compose for Airflow and PostgreSQL
- **Custom Connections:** Startup script automatically configures Airflow connections for the database and API.
- **Extensible:** Modular codebase in [`src`](src) for easy extension and maintenance.

---

## Local Setup

### Prerequisites

- [Docker](https://www.docker.com/products/docker-desktop)
- [Docker Compose](https://docs.docker.com/compose/)

### 1. Clone the Repository

```sh
git clone https://github.com/yourusername/airflow-pollen-etl.git
cd airflow-pollen-etl
```

### 2. Project Structure

```
.
├── dags/
│   └── dag_pollen.py      # Main Airflow DAG for pollen ETL
├── src/                   # Source code for data loading, transformation, etc.
│   └── pollen_concentration/
│       └── tasks/
│           ├── load_pollen_data.py
│           ├── transform_data.py
│           └── save_data_db.py
├── docker-compose.yaml    # Docker Compose configuration
├── startup.sh             # Custom Airflow startup script (creates connections)
└── ...
```

### 3. Environment Configuration

Create a [`.env`](.env) file in the project root (optional, for custom settings):

```env
AIRFLOW_UID=50000
```

### 4. Run a Local PostgreSQL Instance for ETL Data

To store the data extracted and transformed by the ETL job, you need a PostgreSQL instance running locally. You can start one easily with Docker Compose using the following configuration:

```yaml
services:
  db:
    image: postgres:17
    environment:
      POSTGRES_USER: db_user
      POSTGRES_PASSWORD: db_pw
      POSTGRES_DB: db_pollen
    volumes:
      - db-volume:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD", "pg_isready", "-U", "db_user"]
      interval: 10s
      retries: 5
      start_period: 5s
    ports:
      - "5433:5432"

volumes:
  db-volume:
```

This will start a PostgreSQL server on port 5433 of your host. The ETL pipeline will insert data into this database.

### 4. Start the Stack

```sh
docker compose up airflow-init --build
docker compose up -d
```

- The first command initializes Airflow and sets up the database.
- The second command starts all services (Airflow webserver, scheduler, worker, PostgreSQL, Redis).

### 5. Access Airflow

- Open [http://localhost:8080](http://localhost:8080)
- Default credentials:
  - **Username:** airflow
  - **Password:** airflow

### 6. Inspect the DAG

- Go to the Airflow UI and enable/run the **ETL Pollen Data** DAG.

---

## Local Development

Create virtual environment and install requirements.

```sh
python -m venv .venv

#activate local environment
pip install -r reuqirements.txt
```

## Docker Compose Customizations

This project includes several important customizations in the `docker-compose.yaml` file:

- **Custom Startup Script for Scheduler:**
  - The `airflow-scheduler` service uses a custom `entrypoint` set to `/opt/airflow/startup.sh` to automatically configure Airflow connections at container startup.
  - The `startup.sh` script is mounted into the container and made executable.
- **PYTHONPATH Environment Variable:**
  - The `PYTHONPATH` is extended to include `/opt/airflow/src` so that all custom modules in the `src` directory are importable by Airflow.
- **Volume Mounts:**
  - The `src` directory is mounted into `/opt/airflow/src` for all Airflow services, ensuring your custom code is available inside the containers.

These changes allow for a flexible, extensible, and development-friendly Airflow environment.

---

## Further Improvements

- **Notifications:** Add email or Slack notifications for DAG success/failure.
- **Data Quality Checks:** Implement validation steps before loading data.
- **Dynamic Task Mapping:** Parallelize data processing for multiple locations or pollen types.
- **Assets API Integration:** React to changes in the database using Airflow’s Assets API.
- **Monitoring & Logging:** Integrate with external monitoring tools for production readiness.
- **Unit & Integration Tests:** Expand test coverage in the [`src`](src) directory.

---

## Conclusion

This project demonstrates a robust, modular, and reproducible approach to building ETL pipelines with Airflow and Docker.  
Feel free to extend the pipeline, add new data sources, or integrate advanced Airflow features as your needs grow!

---

**Happy automating!** 🚀
