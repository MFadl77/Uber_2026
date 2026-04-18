import os
import pandas as pd
from google.cloud import bigquery
from mage_ai.data_preparation.decorators import data_exporter

os.environ['NO_PROXY'] = '169.254.169.254,metadata.google.internal'
os.environ['http_proxy'] = ''
os.environ['https_proxy'] = ''


@data_exporter
def export_data_to_big_query(data, **kwargs) -> None:
    project_id   = 'project-81b91cdc-6209-424b-bc5'
    dataset_name = 'uber_26_dataset'
    client       = bigquery.Client(project=project_id)

    for table_name, df in data.items():
        table_id   = f"{project_id}.{dataset_name}.{table_name}"
        job_config = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")

        if table_name == 'datetime_dim':
            df['tpep_pickup_datetime']  = pd.to_datetime(df['tpep_pickup_datetime'])
            df['tpep_dropoff_datetime'] = pd.to_datetime(df['tpep_dropoff_datetime'])
            job_config.schema = [
                bigquery.SchemaField("tpep_pickup_datetime",  "DATETIME"),
                bigquery.SchemaField("tpep_dropoff_datetime", "DATETIME"),
            ]
            job_config.autodetect = True

        job = client.load_table_from_dataframe(df, table_id, job_config=job_config)
        job.result()

        print(f"Uploaded: {table_name}")
