
# IPL Data Engineering Pipeline

An end-to-end Data Engineering project using IPL match and ball-by-ball data, Python, Docker, and Google Cloud Platform (GCP).

## Project Overview

This project aims to build a data pipeline that ingests, validates, transforms, and processes IPL datasets before loading them into a BigQuery data warehouse.

## Technology Stack

- Python
- Pandas
- Polars
- Docker
- Google Cloud Run
- Cloud Scheduler
- Pub/Sub
- Apache Beam
- Dataflow
- BigQuery
- Git and GitHub

## Dataset

The project uses two datasets:

- matches.csv
- deliveries.csv

## Project Structure

```text
IPL-Data-Engineering/
├── data/
├── docs/
├── sql/
├── src/
│   ├── ingestion/
│   ├── transformation/
│   └── validation/
├── tests/
└── .gitignore
```

## Planned Pipeline Architecture

Python Ingestion → Cloud Run → Cloud Scheduler → Pub/Sub → Apache Beam / Dataflow → BigQuery

## Data Warehouse Design

Planned warehouse tables:

- fact_ball_events
- dim_match
- dim_player
- dim_team
- dim_venue

## Project Status

Development in progress.
