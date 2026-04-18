# NYC Uber Data Pipeline & Analytics Dashboard

## Overview

An end-to-end data engineering project that analyzes 100K NYC Uber trips from February 2026.  
Raw trip records are extracted, modeled using a Star Schema, loaded into BigQuery, and visualized through an interactive Looker Studio dashboard.

The pipeline is designed to scale easily beyond the sample size without architectural changes.

---

## What I Did
- Built an end-to-end ETL pipeline on Google Cloud Platform  
- Extracted raw data from Google Cloud Storage (GCS)  
- Transformed data using Python (Pandas), including data cleaning, typing, and datetime processing  
- Loaded processed data into BigQuery for analysis  
- Applied a Star Schema (fact & dimension tables) to optimize query performance  
- Wrote SQL queries to extract business insights  
- Developed an interactive dashboard using Looker Studio  

---

## Star Schema

![Schema](images/SCHEMA.png)

---

## Tech Stack

- **Python** (Pandas, DuckDB)
- **SQL** (BigQuery)
- **Google Cloud Platform** (GCS, BigQuery, Compute Engine)
- **Mage.ai** (Pipeline orchestration)
- **Looker Studio** (Dashboard)

---

## Dashboard Preview
The dashboard helps answer important business questions:

- Revenue Analysis: Total revenue and average tip percentage  
- Peak Hours: Identify when demand is highest  
- Demand Hotspots: Top pickup and dropoff locations  
- Payment Behavior: Cash vs card usage distribution 
![Dashboard](images/Uber_2026_db.jpg)

[View Interactive Dashboard](https://datastudio.google.com/reporting/31bba86a-a67f-4bd8-a50a-6ce45e0738e7)

---

## Key Insights

- Total Trips: 100,000  
- Total Revenue: $1.95M  
- Average Fare: $19.48  
- Average Trip Distance: 3.55 miles  
- Average Trip Duration: 16.56 minutes  
- Average Tip Rate: 12.58% of fare  

- 85.1% of trips are paid by credit card  
- Peak demand occurs between 9 AM and 12 PM  
- Top pickup zone: Bedford  
- Top dropoff zone: Borough Park  

---
## Dataset

[TLC Trip Record Data - NYC Open Data](https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2026-01.parquet)
