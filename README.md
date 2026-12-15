<div align="center">

# DATA ENGINEERING & BUSINESS INTELLIGENCE

### Doan Ngoc Anh Tho

**MSc Data Science | Analytics Engineer | Data Analytics Professional**

![SQL](https://img.shields.io/badge/SQL-025E8C?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Amazon Redshift](https://img.shields.io/badge/Amazon_Redshift-8C4FFF?style=for-the-badge)
![Apache NiFi](https://img.shields.io/badge/Apache_NiFi-728E9B?style=for-the-badge)

[GitHub](https://github.com/thodoan0208) | [LinkedIn](https://www.linkedin.com/in/tracy-doan-65472742b/)

</div>

---

## About Me

Data and analytics professional with an MSc in Data Science
and over four years of broader data experience across
Analytics Engineering, Data Analytics, Data Warehousing
and Business Intelligence.

My focus is on transforming complex business data into
reliable analytical datasets, scalable reporting models
and actionable business insights.

---

## Technical Skills

| Domain | Technologies & Skills |
|---|---|
| Programming | Python, SQL |
| Data Engineering | ETL/ELT, Apache NiFi, Amazon S3 |
| Data Warehouse | Amazon Redshift, Dimensional Modeling |
| SQL Development | CTEs, Window Functions, Query Optimization |
| Business Intelligence | Power BI, DAX, Excel, Looker |
| Data Quality | Reconciliation, Validation, UAT |
| Business Analytics | KPI Design, Reporting Automation |
| Collaboration | Jira, Confluence, Stakeholder Management |

---

## Featured Projects

### 1. E-commerce & Retail Marketing Analytics

**SQL | Data Warehouse | Python | Power BI**

- Dimensional data warehouse and star schema.
- Sales, profitability and inventory analytics.
- Customer segmentation and marketing performance.
- Data reconciliation and quality validation.

[View Project](https://github.com/thodoan0208/ecommerce-retail-marketing-analytics)

![Retail Dashboard](https://raw.githubusercontent.com/thodoan0208/ecommerce-retail-marketing-analytics/main/assets/dashboard_overview.png)

---

### 2. Marketing Campaign Performance Analytics

**SQL | Python | Power BI | Marketing Analytics**

- Multi-channel campaign data modeling.
- Acquisition cost and attributed ROAS.
- Conversion funnel and customer analytics.
- Automated data quality checks.

[View Project](https://github.com/thodoan0208/marketing-campaign-analytic)

---

### 3. Product Analytics & User Retention

**SQL | GA4-style Events | BigQuery SQL | Power BI**

- Event-level data warehouse.
- User onboarding and conversion funnels.
- Cohort retention and subscription analytics.
- Product performance reporting.

[View Project](https://github.com/thodoan0208/Build-Project-02-Product-Analytics-User-Retention)

---

### 4. Marketing Mix Modeling & Budget Optimization

**Python | SQL | Regression | Time Series**

- Weekly marketing data warehouse.
- Media contribution and statistical modeling.
- Budget allocation and response curves.
- Model evaluation and sensitivity analysis.

[View Project](https://github.com/thodoan0208/Marketing-Mix-Modeling-Budget-Optimization)

---

## Data Architecture

```mermaid
flowchart LR
    A[Data Sources] --> B[Data Ingestion]
    B --> C[Staging Layer]
    C --> D[ETL / ELT]
    D --> E[Data Warehouse]
    E --> F[Data Marts]
    F --> G[Power BI]
    G --> H[Business Insights]
    C --> I[Data Quality]
    E --> I
    F --> I

Data modeling and quality standards
- Document the grain, primary keys, foreign keys and business meaning of each table.
- Aggregate independent facts before joining to avoid duplicating spend, orders or revenue.
- Reconcile source, staging and analytical totals using repeatable SQL checks.
- Distinguish additive transaction measures from semi-additive inventory and subscription snapshots.
- Define KPI denominators and filter contexts explicitly; use ratios of sums when appropriate.
- Provide versioned source code, reproducible data generation, test logs and transparent limitations.
The retail, campaign, product and MMM projects document local SQLite execution and automated tests in their own repositories. Power BI DAX and dashboard layouts are implementation specifications; Python previews are not native Power BI screenshots.
Professional experience
Analytics Engineer — Sacombank | 2026
Designed and maintained SQL analytical models and ETL/ELT pipelines for sales performance and incentive calculations, using Apache NiFi, Amazon Redshift and Amazon S3. Partnered with Business and Finance on integrated dataset validation.

Product Data Analyst — THACO Group | Feb 2025 – Jan 2026
Developed commercial and channel KPIs, financial data models and dashboards. Automated revenue validation and reconciliation; contributed to data platform migration and UAT.

Data Analyst — FPT Software | Feb 2024 – Dec 2024
Supported exploratory and variance analysis, business requirements, SQL automation and Power BI workflows.

Data Analyst — Wrapex Ltd (Prowrap), UK | Oct 2021 – Nov 2023
Reconciled supplier and cost data and provided operational reports.

Technical skills
Domain	Skills
Database and SQL	Advanced SQL, CTEs, window functions, dimensional modeling, query optimization
ETL/ELT and warehouse	Apache NiFi, Amazon Redshift, Amazon S3, data integration
Data quality	Reconciliation, integrity checks, validation, documentation and UAT
BI	Power BI, DAX, Excel, Looker, business KPI design
Analytics automation	Python, pandas, SQL-based reporting and reusable workflows
Collaboration	Requirements analysis, stakeholder communication, Jira, Confluence
Professional direction
Analytics Engineer · Senior BI Analyst · Data Warehouse Analyst · Data Analytics Specialist

I am developing further expertise in modern data transformation practices, orchestration and production data observability. The current portfolio does not claim a deployed dbt, Fabric or cloud-native production platform.






