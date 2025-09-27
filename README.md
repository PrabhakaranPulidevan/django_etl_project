# 🧠 Python & SQL Assignment (Django Project)

This repository contains a Django-based solution to a Python and SQL assignment focused on ETL (Extract, Transform, Load) operations and data validation for sales data.

## 📄 Contents

- `Python Assignment -Python, SQL.pdf` — Original assignment brief
- `etl_sales_results.csv` — Transformed sales data output
- `validation_summary.txt` — Validation results including total records, sales by region, average net sale, and duplicate checks
- `etl_script.py` — Python script used for ETL processing
- `sales_etl_project/` — Django project folder
- `README.md` — Project documentation

## ⚙️ ETL Overview

The ETL process includes:
- **Extraction** of raw sales data
- **Transformation** to compute `total_sales` and `net_sale` using `ItemPrice` and `PromotionDiscount`
- **Loading** into a structured format for analysis

### Sample Transformed Data

| OrderId              | OrderItemId     | Region | QuantityOrdered | ItemPrice | PromotionDiscount | Total Sales | Net Sale |
|----------------------|-----------------|--------|------------------|-----------|--------------------|-------------|----------|
| 171-0001135-1657958  | 11168926687715  | A      | 1                | 949.0     | 0.0                | 949.0       | 949.0    |
| 171-0001497-9165123  | 19760298917699  | A      | 1                | 699.0     | 0.0                | 699.0       | 699.0    |
| 171-0002127-1363507  | 5949764099083   | A      | 1                | 399.0     | 0.0                | 399.0       | 399.0    |
| 171-0002370-0601169  | 57571868836379  | A      | 1                | 499.0     | 0.0                | 499.0       | 499.0    |
| 171-0004526-2028348  | 33851287891403  | A      | 1                | 1699.0    | 0.0                | 1699.0      | 1699.0   |

## ✅ Validation Summary

- **Total Records**: 41,052  
- **Sales by Region**:  
  - Region A: ₹34,570,984.52  
- **Average Net Sale**: ₹842.13  
- **Duplicate Order IDs**: None found

## 🛠️ Django Setup Instructions


2. Create Project & App
django-admin startproject sales_etl_project
cd sales_etl_project
python manage.py startapp etl_dashboard

3. Register App in settings.py
INSTALLED_APPS = [
    'etl_dashboard',
]


4. Start Server
python manage.py runserver


Visit http://127.0.0.1:8000/ to view the dashboard.
