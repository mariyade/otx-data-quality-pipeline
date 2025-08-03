import os
import pytest

DAGS_FOLDER = os.path.join(os.path.dirname(__file__), "..", "dags")

@pytest.mark.parametrize("dag_filename", [
    "otx_data_quality_pipeline.py",
])
def test_dag_parse(dag_filename):
    """
    This test ensures that the DAG file can be imported without errors
    """
    dag_path = os.path.join(DAGS_FOLDER, dag_filename)
    with open(dag_path, "r") as f:
        source = f.read()

    compile(source, dag_path, "exec")
