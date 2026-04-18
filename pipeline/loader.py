import duckdb
import pandas as pd
from mage_ai.data_preparation.decorators import data_loader


@data_loader
def load_data(*args, **kwargs):
    url = 'https://storage.googleapis.com/uber-data-project-mmo1/yellow_tripdata_2026-02.parquet'

    cols = [
        'VendorID', 'tpep_pickup_datetime', 'tpep_dropoff_datetime',
        'passenger_count', 'trip_distance', 'RatecodeID',
        'store_and_fwd_flag', 'PULocationID', 'DOLocationID',
        'payment_type', 'fare_amount', 'extra', 'mta_tax',
        'tip_amount', 'tolls_amount', 'improvement_surcharge',
        'congestion_surcharge', 'total_amount'
    ]

    query = f"SELECT {', '.join(cols)} FROM read_parquet('{url}') LIMIT 100000"
    df = duckdb.query(query).to_df()

    return df
