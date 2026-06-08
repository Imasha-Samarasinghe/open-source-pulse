# Open Source Pulse

Open Source Pulse is a modern data engineering project that tracks and analyses GitHub activity using real GH Archive data.

The pipeline ingests millions of GitHub events, processes them with PySpark, stores them in Snowflake, and visualises insights in a Streamlit dashboard.

---

## Dashboard Preview

### Activity Timeline

![Dashboard 1](assets/1.png)

### Repository Leaderboard

![Dashboard 2](assets/2.png)

### Language Trends

![Dashboard 3](assets/3.png)

### AI Repository Analytics

![Dashboard 4](assets/4.png)

---

## Tech Stack

* Terraform
* AWS S3
* Python
* PySpark (Databricks)
* Snowflake
* dbt
* Streamlit

---

## Pipeline Overview

GH Archive → AWS S3 → Databricks (PySpark) → Snowflake → dbt → Streamlit Dashboard

---

## What This Project Does

* Downloads GitHub event data from GH Archive
* Stores raw files in AWS S3
* Processes and aggregates data using PySpark
* Loads transformed data into Snowflake
* Builds analytics models with dbt
* Displays insights in a Streamlit dashboard

---

## Example Insights

* Most active GitHub repositories
* Trending programming languages
* AI-related repository activity
* GitHub activity by hour
* Most starred projects of the day

---


---

## Features

* Infrastructure as Code using Terraform
* Partitioned raw data lake on S3
* PySpark transformations on Databricks
* Snowflake data warehouse
* dbt staging and marts models
* Interactive Streamlit dashboard


---

## Dataset

Source: GH Archive

The pipeline processes around 3.5 million GitHub events for a single day of activity.


