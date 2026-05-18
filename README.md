# slooze-data-engineering  

# Slooze Data Engineering Assignment

A production-style end-to-end Data Engineering project that collects industrial product data from IndiaMART, processes it through an ETL pipeline, and performs Exploratory Data Analysis (EDA) to generate business insights.

---

# Project Overview

This project demonstrates practical Data Engineering concepts including:

- Web scraping
- Data extraction
- ETL processing
- Data cleaning
- Structured storage
- Exploratory Data Analysis
- Visualization
- Logging and retry mechanisms
- Modular software architecture

The scraper collects product information from IndiaMART categories such as:

- Industrial Machinery
- Electronics
- Solar Products
- Textile Machinery

---

# Tech Stack

| Technology | Purpose |
|---|---|
| Python 3 | Core Programming |
| Requests | HTTP Requests |
| BeautifulSoup4 | HTML Parsing |
| Pandas | Data Processing |
| Matplotlib | Visualization |
| Seaborn | Statistical Charts |
| Plotly | Interactive Charts |
| Jupyter Notebook | EDA |
| Docker | Containerization |

---

# Project Architecture

```text
                 +------------------+
                 |  IndiaMART Site  |
                 +------------------+
                          |
                          v
                 +------------------+
                 |    Scraper       |
                 +------------------+
                          |
                          v
                 +------------------+
                 |     Parser       |
                 +------------------+
                          |
                          v
                 +------------------+
                 |   Data Cleaning  |
                 +------------------+
                          |
                          v
                 +------------------+
                 | Structured Export|
                 +------------------+
                     |          |
                     v          v
                  CSV File   JSON File
                          |
                          v
                 +------------------+
                 |       EDA        |
                 +------------------+
```

---

# Project Structure

```text
slooze-data-engineering/
│
├── crawler/
│   ├── scraper.py
│   ├── parser.py
│   ├── utils.py
│   ├── config.py
│
├── data/
│   ├── raw/
│   ├── processed/
│
├── eda/
│   ├── analysis.ipynb
│
├── output/
│   ├── products.csv
│   ├── products.json
│
├── requirements.txt
├── README.md
├── Dockerfile
├── main.py
└── .gitignore
```

---

# Features

## Data Collection
- Scrapes product listings from IndiaMART
- Extracts:
  - Product Name
  - Price
  - Supplier Name
  - Supplier Location
  - Rating
  - Category
  - Product URL
  - Minimum Order Quantity

---

## ETL Pipeline
- Data extraction
- Data transformation
- Missing value handling
- Structured exports

---

## Reliability Features
- Retry mechanism
- Exception handling
- Logging
- Request headers
- Delays between requests

---

## Data Export
Exports cleaned data into:

- CSV
- JSON

---

## EDA Features
The notebook includes:

- Price Distribution Analysis
- Missing Value Analysis
- Supplier Location Analysis
- Product Category Distribution
- Keyword Frequency Analysis
- Business Insights

---

# Installation Guide

## 1. Clone Repository

```bash
git clone <repository-url>
cd slooze-data-engineering
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# How to Run

## Execute Scraper

```bash
python main.py
```

---

# Output Files

After execution:

```text
output/
├── products.csv
├── products.json
```

---

# Run EDA Notebook

Start Jupyter Notebook:

```bash
jupyter notebook
```

Open:

```text
eda/analysis.ipynb
```

Run all cells.

---

# Docker Setup

## Build Docker Image

```bash
docker build -t slooze-project .
```

## Run Container

```bash
docker run slooze-project
```

---

# Sample Output

## CSV Example

| product_name | price | supplier_location |
|---|---|---|
| Industrial Compressor | 45000 | Mumbai |
| Solar Panel 500W | 12000 | Ahmedabad |

---

## JSON Example

```json
{
    "product_name": "Industrial Air Compressor",
    "price": "45000",
    "supplier_name": "ABC Machinery",
    "supplier_location": "Mumbai",
    "rating": "4.5"
}
```

---

# Exploratory Data Analysis

## Charts Generated

- Price Distribution
- Category-wise Product Counts
- Top Supplier Locations
- Missing Data Heatmap
- Most Common Product Keywords

---

# Business Insights

## Key Findings

### 1. Supplier Concentration
Most industrial suppliers are concentrated in:
- Mumbai
- Ahmedabad
- Delhi
- Surat

---

### 2. High Average Pricing
Industrial machinery products show the highest average prices.

---

### 3. Missing Data Trends
Many low-cost listings lack:
- Ratings
- MOQ information
- Supplier details

---

### 4. Data Quality Issues
Observed inconsistencies:
- Mixed currency formats
- Missing pricing symbols
- Duplicate product titles

---

# Logging & Monitoring

The project uses Python logging for:
- Request tracking
- Error handling
- Retry monitoring
- Scraping status updates

Example:

```text
INFO - Fetching URL...
INFO - Collected 25 products
ERROR - Failed request retrying...
```

---

# Challenges Faced

## 1. Dynamic Website Structure
IndiaMART uses dynamic rendering for some listings.

## 2. Anti-Scraping Protection
Implemented:
- Delays
- Retry handling
- Browser headers

## 3. Inconsistent HTML Structure
Some product cards contain missing or malformed fields.

---

# Future Improvements

- Async scraping using aiohttp
- Apache Airflow orchestration
- PostgreSQL integration
- AWS S3 storage
- Streamlit dashboard
- Selenium support for dynamic pages
- Automated scheduling using cron jobs

---

# Software Engineering Practices Used

- Modular architecture
- Reusable functions
- Exception handling
- Config-driven development
- Logging
- Clean code principles
- Production-style folder structure

---

# Author

Ganesh Sonawane

Python Backend Developer | Data Engineering Enthusiast

---

# License

This project is developed for educational and take-home assignment purposes.
