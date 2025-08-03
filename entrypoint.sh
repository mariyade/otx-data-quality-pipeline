#!/bin/bash

airflow db init

airflow users create \
    --username admin \
    --firstname Airflow \
    --lastname Admin \
    --role Admin \
    --email admin@example.com \
    --password admin || true

airflow scheduler &
exec airflow webserver