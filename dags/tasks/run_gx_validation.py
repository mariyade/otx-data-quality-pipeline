import great_expectations as gx
import os
import shutil

def validate_data():
    context_path = "/opt/airflow/gx"
    context = gx.get_context(context_root_dir=context_path)

    checkpoint = context.checkpoint_store.get_checkpoint("otx_data_checkpoint")
    result = context.run_checkpoint(checkpoint=checkpoint)

    if not result["success"]:
        raise Exception("Data validation failed.")
    print("Data validation passed.")

    context.build_data_docs()

    report_src = os.path.join(
        context.root_directory,
        "uncommitted", "data_docs", "local_site", "index.html"
    )
    report_dest = "/opt/airflow/output/otx_validation_report.html"
    os.makedirs(os.path.dirname(report_dest), exist_ok=True)
    if os.path.exists(report_src):
        shutil.copy(report_src, report_dest)
        print(f"Report saved to {report_dest}")
    else:
        print("Validation report not found.")
