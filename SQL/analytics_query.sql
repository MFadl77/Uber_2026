SELECT
    f.VendorID,
    f.fare_amount,
    f.extra,
    f.mta_tax,
    f.tip_amount,
    f.tolls_amount,
    f.improvement_surcharge,
    f.congestion_surcharge,
    f.total_amount,
    pz.Zone    AS pickup_zone,
    pz.Borough AS pickup_borough,
    dz.Zone    AS dropoff_zone,
    dz.Borough AS dropoff_borough,
    d.tpep_pickup_datetime,
    d.tpep_dropoff_datetime,
    d.pick_hour,
    d.pick_day,
    d.pick_month,
    d.pick_year,
    d.pick_weekday,
    p.passenger_count,
    t.trip_distance,
    r.rate_code_name,
    pay.payment_type_name,
    DATETIME_DIFF(d.tpep_dropoff_datetime, d.tpep_pickup_datetime, MINUTE) AS trip_duration

FROM `project-81b91cdc-6209-424b-bc5.uber_26_dataset.fact_table` f

LEFT JOIN `project-81b91cdc-6209-424b-bc5.uber_26_dataset.datetime_dim`         d   ON f.datetime_id         = d.datetime_id
LEFT JOIN `project-81b91cdc-6209-424b-bc5.uber_26_dataset.passenger_count_dim`  p   ON f.passenger_count_id  = p.passenger_count_id
LEFT JOIN `project-81b91cdc-6209-424b-bc5.uber_26_dataset.trip_distance_dim`    t   ON f.trip_distance_id    = t.trip_distance_id
LEFT JOIN `project-81b91cdc-6209-424b-bc5.uber_26_dataset.rate_code_dim`        r   ON f.rate_code_id        = r.rate_code_id
LEFT JOIN `project-81b91cdc-6209-424b-bc5.uber_26_dataset.payment_type_dim`     pay ON f.payment_type_id     = pay.payment_type_id
LEFT JOIN `project-81b91cdc-6209-424b-bc5.uber_26_dataset.taxi_zone_lookup`     pz  ON f.pickup_location_id  = pz.LocationID
LEFT JOIN `project-81b91cdc-6209-424b-bc5.uber_26_dataset.taxi_zone_lookup`     dz  ON f.dropoff_location_id = dz.LocationID
