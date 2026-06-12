# 🛒 Real-time E-commerce Data Analytics Platform

![Architecture Architecture](https://img.shields.io/badge/Architecture-Real--time-success)
![Data Warehouse](https://img.shields.io/badge/Data_Warehouse-StarRocks-blue)
![CDC](https://img.shields.io/badge/CDC-Debezium-orange)
![Streaming](https://img.shields.io/badge/Streaming-Kafka-black)
![Transformation](https://img.shields.io/badge/Transformation-dbt-FF69B4)
![BI](https://img.shields.io/badge/BI-Power_BI-yellow)

## 📖 Project Overview
This project is an end-to-end **Real-time Data Engineering Pipeline** built to process and analyze E-commerce data. It captures live database changes (CDC), streams them through Kafka, loads them into an OLAP database (StarRocks), and transforms the raw data into business-ready Data Marts using dbt, finally visualizing the insights via Power BI.

## 🏛️ System Architecture

1. **Source System (PostgreSQL)**: Acts as the operational application database for the E-commerce platform (`thelook`), storing users, products, orders, and events. A Python script simulates live traffic by continuously streaming CSV data into this database.
2. **Change Data Capture (Debezium)**: Connects to PostgreSQL, reads the Write-Ahead Log (WAL), and instantly pushes row-level changes into Kafka.
3. **Message Broker (Apache Kafka & Zookeeper)**: Buffers and streams the CDC events in real-time, ensuring zero data loss and decoupled architecture.
4. **Data Warehouse (StarRocks)**: A lightning-fast OLAP database that natively consumes data directly from Kafka topics using StarRocks `Routine Load`.
5. **Data Transformation (dbt)**: Transforms the raw, nested event data in StarRocks into structured **Staging** tables and aggregated **Data Marts** tailored for business reporting.
6. **Data Visualization (Power BI)**: Connects directly to the StarRocks Data Marts to render dynamic Dashboards.

## 🛠️ Tech Stack
- **PostgreSQL**: Operational Database
- **Debezium & Kafka Connect**: CDC Engine
- **Apache Kafka**: Streaming Platform
- **StarRocks**: OLAP Database
- **dbt (Data Build Tool)**: Analytics Engineering
- **Python**: Data generation & Orchestration
- **Docker Compose**: Containerization
- **Power BI**: Business Intelligence

## 🚀 How to Run the Project

### 1. Start the Infrastructure
```bash
docker-compose up -d
```
This boots up Postgres, Zookeeper, Kafka, Kafka Connect, and StarRocks.

### 2. Register the Debezium Connector
```bash
python scripts/register_connector.py
```

### 3. Initialize the Data Warehouse
```bash
python scripts/setup_starrocks.py
```
This creates the DDL tables and the Kafka Routine Load jobs in StarRocks.

### 4. Run the Data Simulator
```bash
python scripts/replay.py
```
This script will stream data from CSV files directly into PostgreSQL, triggering the entire pipeline.

### 5. Transform Data with dbt
```bash
cd ecommerce_dbt
dbt run --profiles-dir .
```

## 📊 Data Marts (Business Layer)
The dbt transformation produces 3 highly optimized reporting tables:
- `mart_daily_sales`: Daily snapshot of revenue and order volumes.
- `mart_product_performance`: Detailed metrics of sales and profit per product.
- `mart_user_funnel`: Conversion funnel tracking from Page Visit -> Product View -> Add to Cart -> Purchase.

## 📈 Power BI Dashboards
*(Attach screenshot of your Power BI Dashboard here)*
