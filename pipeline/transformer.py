import pandas as pd
from mage_ai.data_preparation.decorators import transformer


@transformer
def transform(df: pd.DataFrame, *args, **kwargs):
    df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'])
    df['tpep_dropoff_datetime'] = pd.to_datetime(df['tpep_dropoff_datetime'])
    df = df.drop_duplicates().reset_index(drop=True)
    df['trip_id'] = df.index

    datetime_dim = df[['tpep_pickup_datetime', 'tpep_dropoff_datetime']].copy()
    datetime_dim['datetime_id'] = df['trip_id']
    datetime_dim['pick_hour']    = datetime_dim['tpep_pickup_datetime'].dt.hour
    datetime_dim['pick_day']     = datetime_dim['tpep_pickup_datetime'].dt.day
    datetime_dim['pick_month']   = datetime_dim['tpep_pickup_datetime'].dt.month
    datetime_dim['pick_year']    = datetime_dim['tpep_pickup_datetime'].dt.year
    datetime_dim['pick_weekday'] = datetime_dim['tpep_pickup_datetime'].dt.weekday
    datetime_dim['drop_hour']    = datetime_dim['tpep_dropoff_datetime'].dt.hour
    datetime_dim['drop_day']     = datetime_dim['tpep_dropoff_datetime'].dt.day
    datetime_dim['drop_month']   = datetime_dim['tpep_dropoff_datetime'].dt.month
    datetime_dim['drop_year']    = datetime_dim['tpep_dropoff_datetime'].dt.year
    datetime_dim['drop_weekday'] = datetime_dim['tpep_dropoff_datetime'].dt.weekday

    def create_dim(dataframe, col_name, id_col_name):
        dim = dataframe[[col_name]].drop_duplicates().reset_index(drop=True)
        dim[id_col_name] = dim.index
        return dim

    passenger_count_dim  = create_dim(df, 'passenger_count', 'passenger_count_id')

    df['trip_distance']  = df['trip_distance'].round(2)
    trip_distance_dim    = create_dim(df, 'trip_distance', 'trip_distance_id')

    pickup_location_dim  = create_dim(df, 'PULocationID', 'pickup_location_id')
    dropoff_location_dim = create_dim(df, 'DOLocationID', 'dropoff_location_id')

    rate_code_type = {
        1: "Standard rate", 2: "JFK", 3: "Newark",
        4: "Nassau or Westchester", 5: "Negotiated fare",
        6: "Group ride", 99: "Null/unknown"
    }
    rate_code_dim = create_dim(df, 'RatecodeID', 'rate_code_id')
    rate_code_dim['rate_code_name'] = rate_code_dim['RatecodeID'].map(rate_code_type)

    payment_type_name = {
        0: "Flex Fare trip", 1: "Credit card", 2: "Cash",
        3: "No charge", 4: "Dispute", 5: "Unknown", 6: "Voided trip"
    }
    payment_type_dim = create_dim(df, 'payment_type', 'payment_type_id')
    payment_type_dim['payment_type_name'] = payment_type_dim['payment_type'].map(payment_type_name)

    fact_table = (
        df.merge(passenger_count_dim,  on='passenger_count')
          .merge(trip_distance_dim,    on='trip_distance')
          .merge(rate_code_dim,        on='RatecodeID')
          .merge(pickup_location_dim,  on='PULocationID')
          .merge(dropoff_location_dim, on='DOLocationID')
          .merge(payment_type_dim,     on='payment_type')
    )
    fact_table['datetime_id'] = fact_table['trip_id']
    fact_table = fact_table[[
        'VendorID', 'datetime_id', 'passenger_count_id', 'trip_distance_id',
        'rate_code_id', 'store_and_fwd_flag', 'pickup_location_id',
        'dropoff_location_id', 'payment_type_id', 'fare_amount', 'extra',
        'mta_tax', 'tip_amount', 'tolls_amount', 'improvement_surcharge',
        'congestion_surcharge', 'total_amount'
    ]]

    return {
        "datetime_dim":        datetime_dim,
        "passenger_count_dim": passenger_count_dim,
        "trip_distance_dim":   trip_distance_dim,
        "rate_code_dim":       rate_code_dim,
        "pickup_location_dim": pickup_location_dim,
        "dropoff_location_dim":dropoff_location_dim,
        "payment_type_dim":    payment_type_dim,
        "fact_table":          fact_table
    }
