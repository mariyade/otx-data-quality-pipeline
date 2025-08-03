# OTX Data Quality Pipeline

This project is a data validation and testing pipeline using real-world cybersecurity data from AlienVault OTX (Open Threat Exchange) https://otx.alienvault.com. 
Great Expectations is used to validate data, and Pytest is used to check that the Airflow DAG is parsed and scheduled correctly.

---

### Data Flow

- `fetch_otx` — Downloads indicators from OTX API

- `pseudonymize` — Replaces indicators with fake*type*index and masks descriptions

- `save_to_csv` — Stores result in gx/uncommitted/data/otx_data.csv

- `run_gx_validation` — Runs Great Expectations otx_data_checkpoint 

---

### Data Validation with Great Expecations

Validation of data is performed using the expectation suite and checks:

- No nulls in *otx_id*, *indicator*, *description*, *created*

- *created* matches format %Y-%m-%dT%H:%M:%S

- *indicator_pseudo* contains at least one *

---

### DAG Parse Test

A test is included under:
tests/test_dag_import.py

Run with:
pytest tests/

---

### Run Instructions

1. Set OTX_API_KEY in your environment. You can configure the key at https://otx.alienvault.com 

2. Run DAG manually or trigger via Airflow UI.

Outputs appear in: gx/uncommitted/data/otx_data.csv

Validation report is saved to `/opt/airflow/output/otx_validation_report.html`

---

If you have any questions or feedback, feel free to reach out to me:

Mariya Danilova
[LinkedIn](https://www.linkedin.com/in/mariya-danilova-a31788138)
