# Azure Superstore Analysis

End-to-end business analytics project on Microsoft Azure using the Superstore Sales dataset: from cloud storage and SQL to machine learning and a Power BI dashboard.

## Goal
Find out what drives sales and profit across products, regions and customer segments, and turn the findings into business recommendations.

## Data
- Source: [Superstore Sales dataset on Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final) by Vivek Chowdhury
- The raw CSV is stored in Azure Blob Storage (container: `raw-data`) and is not included in this repo.
- To run this project, download the dataset from Kaggle and place it in the `data/` folder.

## Tech Stack
- Azure Blob Storage
- Azure SQL Database
- Azure Machine Learning
- Python (pandas, scikit-learn)
- Power BI

## Project Structure
- `data/` – local copy of the dataset (ignored by Git)
- `sql/` – business queries
- `notebooks/` – data exploration and modelling
- `dashboard/` – Power BI files and screenshots

## Progress
- [x] Azure setup: resource group and storage account
- [x] Raw data uploaded to Blob Storage
- [ ] Azure SQL Database and business queries
- [ ] Exploratory analysis in Python
- [ ] Machine learning model
- [ ] Power BI dashboard
- [ ] Final write-up

## Author
Cael
