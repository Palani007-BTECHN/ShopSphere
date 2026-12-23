# 🛒 ShopSphere – E-Commerce Data Integration Platform

### Integrating Website & Mobile Commerce Data into a Unified Analytics Platform

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458?logo=pandas)
![MySQL](https://img.shields.io/badge/MySQL-Database-4479A1?logo=mysql&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20Application-black?logo=flask)
![Excel](https://img.shields.io/badge/Excel-Analytics-217346?logo=microsoftexcel)
![Status](https://img.shields.io/badge/Project-Academic%20Submission-success)

---

## 📌 Project Overview

**ShopSphere** is an E-Commerce Data Integration Platform designed to combine data from multiple online sales channels, including website orders and mobile application orders, into a unified and structured data environment.

In a multi-channel e-commerce business, information is often distributed across different systems. This creates challenges in data consistency, product mapping, customer identification, reporting and business analysis.

ShopSphere addresses these challenges through a structured ETL pipeline that integrates, cleans, transforms, validates and reconciles data before making it available for database analysis and dashboard visualization.

The platform also includes a Flask-based web application and an Excel business dashboard to support data exploration and reporting.

## 🎯 Project Objectives

- Integrate website and mobile application order data.
- Standardize product information using product mapping.
- Clean and transform inconsistent datasets.
- Generate a unified order dataset.
- Load structured data into MySQL.
- Validate data quality and reconcile records.
- Generate business reports and analytical insights.
- Provide interactive dashboard-based data exploration.

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Website Orders CSV] --> C[Data Profiling]
    B[Mobile Orders CSV] --> C
    D[Customers / Products / Payments / Deliveries] --> C

    C --> E[Data Integration]
    E --> F[Product Mapping]
    F --> G[Data Cleaning & Transformation]
    G --> H[Unified E-Commerce Dataset]

    H --> I[MySQL Database]
    H --> J[Data Reconciliation]

    I --> K[Business Analysis]
    J --> L[Validation Reports]

    K --> M[Business Reports]
    M --> N[Excel Dashboard]
    I --> O[Flask Web Application]
    H --> O
```

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | ETL pipeline and data processing |
| Pandas | Data cleaning, transformation and integration |
| NumPy | Numerical operations |
| MySQL | Structured database storage |
| MySQL Connector | Python–MySQL connectivity |
| Flask | Web application and API |
| HTML | Dashboard interface |
| Excel / OpenPyXL | Business dashboard and reporting |
| SQL | Database schema, validation and analytical queries |
| Git & GitHub | Version control and collaboration |

## 🔄 ETL Pipeline

The project follows a modular, multi-stage data engineering workflow.

### Stage 1 – Data Profiling
- Examine source datasets.
- Identify missing and inconsistent values.
- Generate source profiling reports.

### Stage 2 – Data Integration
- Integrate website and mobile order records.
- Standardize source information.
- Map product information using mapping files.

### Stage 3 – Data Cleaning & Transformation
- Handle missing and invalid records.
- Standardize data formats.
- Transform datasets into structured tables.
- Generate unified order records.

### Stage 4 – Database Loading
- Create and prepare MySQL database tables.
- Load processed datasets.
- Support incremental data loading.

### Stage 5 – Data Reconciliation
- Compare integrated and processed records.
- Identify reconciliation issues.
- Generate validation reports.

### Stage 6 – Business Reporting
- Generate business-level analytical reports.
- Prepare data for sales and operational analysis.

### Stage 7 – Dashboard Development
- Generate an Excel dashboard.
- Provide a Flask-based web interface.
- Support filtering of dashboard information.

## 📊 Key Features

- **Multi-Source Integration:** Combines website and mobile commerce datasets.
- **Automated ETL Workflow:** Executes profiling, integration, cleaning and reporting stages.
- **Product Mapping:** Standardizes product information across sales channels.
- **Data Quality Management:** Identifies invalid, missing and inconsistent records.
- **MySQL Integration:** Stores processed e-commerce data in structured tables.
- **Data Reconciliation:** Generates reports to identify differences and data-quality issues.
- **Business Intelligence:** Produces business reports and an Excel dashboard.
- **Web Dashboard:** Flask application with filtering by date, source, city, category and order status.
- **Incremental Processing:** Demonstrates handling of new and changed incoming records.

## 📁 Project Structure

```text
ShopSphere/
│
├── config/
│   └── db_config.py
│
├── data/
│   ├── raw/
│   ├── mapping/
│   ├── incoming/
│   ├── incoming_sample/
│   └── cleaned/
│
├── src/
│   ├── common.py
│   ├── m1_profile_data.py
│   ├── m1_integrate.py
│   ├── m1_generate_sample_data.py
│   ├── m2_clean_transform.py
│   ├── m3_load_mysql.py
│   ├── m4_reconcile.py
│   ├── m4_business_report.py
│   └── m4_build_dashboard.py
│
├── sql/
│   ├── 01_schema.sql
│   ├── 02_validation.sql
│   ├── 03_business_reports.sql
│   └── 04_reconciliation.sql
│
├── reports/
├── dashboard/
│   └── ShopSphere_Dashboard.xlsx
│
├── web/
│   ├── app.py
│   └── index.html
│
├── tests/
│   ├── test_acceptance.py
│   └── test_api.py
│
├── docs/
├── run_pipeline.py
├── requirements.txt
└── README.md
```

## 🚀 Installation & Setup

### Prerequisites

- Python 3.10 or higher
- MySQL 8.0 (for full database integration)
- VS Code
- Git

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ShopSphere_Submission/complete_project
```

### 2. Create a Virtual Environment

**Windows:**

```powershell
python -m venv venv
venv\Scripts\activate
```

**Linux / WSL / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure MySQL

Set the database credentials using environment variables.

**Linux / WSL:**

```bash
export DB_HOST=localhost
export DB_PORT=3306
export DB_USER=root
export DB_PASSWORD=your_mysql_password
```

**Windows PowerShell:**

```powershell
$env:DB_HOST="localhost"
$env:DB_PORT="3306"
$env:DB_USER="root"
$env:DB_PASSWORD="your_mysql_password"
```

Never commit actual database passwords or credentials to GitHub.

## ▶️ Running the Project

### Run the Complete ETL Pipeline

```bash
python run_pipeline.py
```

### Run Without MySQL

```bash
python run_pipeline.py --no-db
```

### Generate New Sample Data

```bash
python run_pipeline.py --new-data
```

### Start the Flask Web Application

```bash
python web/app.py
```

Open your browser:

```text
http://localhost:5000
```

### Run Project Tests

```bash
python tests/test_acceptance.py
```

For API testing, start the Flask application in one terminal and run this in another:

```bash
python tests/test_api.py
```

## 📈 Dashboard & Reports

The project generates business and data-quality outputs, including:

- Source profiling reports.
- Data quality summaries.
- Reconciliation issue reports.
- Business analysis reports.
- Excel-based business dashboard.
- Web-based dashboard with data filtering.

The Excel dashboard is available at:

`dashboard/ShopSphere_Dashboard.xlsx`

## 🧪 Testing & Validation

The project includes acceptance tests and API tests to verify important application and data-processing functionality.

Validation and reconciliation SQL scripts are available in the `sql/` directory.

## 👥 Team Contributions

This project was developed collaboratively with a four-member team.

| Team Member | Responsibility |
|---|---|
| Member 1 | Data profiling and data integration |
| Member 2 | Python data cleaning, transformation and testing |
| Member 3 | MySQL database design and incremental data loading |
| Member 4 | Data reconciliation, business reporting and dashboard development |

Detailed contributions are documented in the `docs/` directory.

## 🔮 Future Enhancements

- Integration with cloud-based data storage platforms.
- Automated ETL scheduling and monitoring.
- Advanced sales forecasting and predictive analytics.
- Real-time order data ingestion.
- Enhanced interactive business intelligence dashboards.
- Role-based authentication and access management.
- Deployment using cloud infrastructure.

## 🎓 Project Information

**Project Name:** ShopSphere – E-Commerce Data Integration Platform

**Domain:** Data Engineering | E-Commerce | Business Intelligence

**Project Type:** Academic / Team Project

**Core Technologies:** Python, Pandas, SQL, MySQL, Flask and Excel

---

**ShopSphere – Transforming Multi-Channel E-Commerce Data into Unified Business Insights.**
