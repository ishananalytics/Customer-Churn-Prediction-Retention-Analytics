# Customer Churn Prediction & Retention Analytics

## Project Overview

This project analyzes customer churn behavior and identifies high-risk customers using ETL processes, SQL analytics, Python, SQLite, and Power BI dashboards.

## Business Problem

Customer churn directly impacts revenue and profitability. The goal of this project is to identify churn patterns, measure revenue loss, segment customer risk levels, and support retention strategies through data-driven insights.

## Dataset

* IBM Telco Customer Churn Dataset
* 7,043 customer records
* 21 original features

## Technologies Used

* Python
* Pandas
* SQL
* SQLite
* Power BI
* ETL Pipeline
* Git & GitHub

## ETL Process

### Extract

* Loaded customer churn dataset using Pandas

### Transform

* Cleaned missing values
* Converted data types
* Created Churn_Flag
* Created Customer_Lifetime_Value (CLV)
* Created Risk_Level segmentation

### Load

* Loaded cleaned data into SQLite database

## Key Metrics

* Total Customers
* Churn Rate
* Revenue Loss
* Customer Lifetime Value
* Risk Segmentation

## Power BI Dashboard

Dashboard includes:

* Churn by Contract Type
* Churn by Gender
* Risk Level Distribution
* Customer Insights

## Project Structure

Customer-Churn-Prediction-Retention-Analytics/
│
├── data/
├── etl/
├── python/
├── sql/
├── powerbi/
├── screenshots/
├── churn_analytics.db
└── README.md

## Results

* Identified high-risk customer segments
* Measured churn impact on revenue
* Generated retention-focused business insights
* Built an end-to-end analytics workflow
