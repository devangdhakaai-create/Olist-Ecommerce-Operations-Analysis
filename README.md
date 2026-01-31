# Olist-Ecommerce-Operations-Analysis

🇧🇷 Brazil Customer Geographic Distribution Analysis

📌 Project Overview

This project analyzes the geographic distribution of customers across Brazil using customer-level data.
The objective is to identify regional concentration, urban dominance, and potential expansion opportunities based purely on customer location attributes.

The project focuses on data cleaning, exploratory analysis, visualization, and business interpretation, following an industry-style analytical workflow.

🎯 Business Problem

Understanding where customers are located is a foundational step for:

* Market expansion planning
* Regional marketing strategy
* Risk assessment due to geographic concentration

This analysis answers:

Which states and cities dominate the customer base?
How concentrated is customer presence geographically?
Are there signs of over-dependence on specific regions?

📂 Dataset

Source: Brazilian E-Commerce Public Dataset (Olist) – Customers Table
Records: 99,000+ customers

Columns Used:

customer_id – Platform-specific customer identifier
customer_unique_id – Unique individual customer
customer_zip_code_prefix – Location clustering indicator
customer_city – Customer city
customer_state – Customer state

⚠️ Note: This project intentionally focuses only on the customers dataset, without orders or revenue data.

🛠 Tools & Technologies

1. Python
2. Pandas
3. Matplotlib
4. Jupyter Notebook

Git & GitHub

🧹 Data Cleaning & Preparation

* Normalized column names
* Removed duplicate records
* Validated customer identifier uniqueness
* Ensured consistent city and state formatting

📊 Analysis Performed

* State-level customer distribution
* Top cities by customer count
* ZIP code prefix clustering
* Comparison between customer_id and customer_unique_id

📈 Visualizations

* All plots are saved in the Images/ folder.
* Customer distribution by state
* Top 10 cities by customer count
* High-density ZIP code regions

🔍 Key Insights

* Customer distribution is heavily concentrated in São Paulo (SP)
* Major urban centers dominate the platform’s customer base
* High geographic concentration introduces market saturation risk
* Several states show low penetration, indicating expansion potential
* ZIP-level clustering enables hyper-local targeting strategies

📌 Conclusion

The analysis reveals a strong geographic skew toward a small number of regions, particularly large metropolitan areas.
From a business perspective, this suggests:
    * Opportunities for regional expansion
    * Risk mitigation through diversification
    * Targeted marketing using ZIP-level insights

📁 Project Structure

Brazil-Customer-Geographic-Distribution-Analysis/
├── Data/
│   └── customers.csv
├── Notebooks/
│   ├── Olist-Data-Analysis.ipynb
├── Images/
├── Report.pdf
├── README.md

🚀 How to Run

1. Clone the repository
2. Install dependencies (pandas, matplotlib)
3. Open notebooks in order inside the Notebooks/ folder

👤 Author

Devang Dhaka
Data Analysis & Python