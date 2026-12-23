# E-Commerce Sales Analysis Using Python

## Project Overview

The E-Commerce Sales Analysis project is a data analysis project developed using Python, Pandas, NumPy, and Matplotlib.

The main goal of this project is to analyze e-commerce sales data, identify business trends, understand customer purchasing behavior, and generate useful business reports.

## Objectives

- Analyze total sales revenue.
- Identify the best-selling products.
- Find the highest-revenue products.
- Analyze customer purchasing behavior.
- Compare category-wise revenue.
- Analyze monthly sales performance.
- Visualize sales data using charts.
- Export business reports into CSV, Excel, and TXT formats.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data analysis and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| OpenPyXL | Excel file export |

## Project Structure

```text
Ecommerce_Sales_Analysis/
│
├── dataset/
│   └── sales.csv
│
├── output/
│   ├── product_report.csv
│   ├── product_report.xlsx
│   ├── business_report.xlsx
│   ├── product_revenue.png
│   ├── monthly_revenue.png
│   └── business_summary.txt
│
├── main.py
└── README.md
```

## Dataset Description

The project uses a sample e-commerce sales dataset containing 10 orders.

| Column | Description |
|---|---|
| order_id | Unique order ID |
| customer | Customer name |
| product | Product name |
| category | Product category |
| quantity | Number of units purchased |
| price | Price per unit |
| date | Order date |

## Key Analysis Performed

### 1. Revenue Analysis
- Total revenue calculation.
- Product-wise revenue analysis.
- Average order revenue.

### 2. Product Analysis
- Best-selling product by quantity.
- Highest-revenue product.
- Product performance comparison.

### 3. Customer Analysis
- Customer-wise revenue.
- Highest-spending customer.
- Customer order counts.

### 4. Category Analysis
- Category-wise revenue.
- Highest-performing category.
- Category contribution percentage.

### 5. Monthly Sales Analysis
- Monthly revenue calculation.
- Monthly sales growth.
- Highest-revenue month.

## Business Insights

Based on the sample dataset:

| Metric | Result |
|---|---:|
| Total Revenue | ₹2,96,200 |
| Total Orders | 10 |
| Average Order Revenue | ₹29,620 |
| Best-Selling Product | Headphones |
| Highest Revenue Product | Laptop |
| Highest Spending Customer | Arun |
| Top Category | Electronics |

### Important Findings

- Laptop generated the highest revenue.
- Headphones had the highest sales quantity.
- Arun was the highest-spending customer.
- Electronics was the highest-revenue category.
- January generated the highest monthly revenue.

## Data Visualization

The project generates:
- Product-wise revenue bar chart.
- Monthly revenue trend line chart.

## Report Generation

The project exports reports in three formats:

- CSV – Product revenue report.
- Excel – Product, customer, and category reports.
- TXT – Final business summary report.

## Installation

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project

```bash
cd Ecommerce_Sales_Analysis
```

### Step 3: Install dependencies

```bash
pip install pandas numpy matplotlib openpyxl
```

### Step 4: Run the project

```bash
python main.py
```

## Future Improvements

- Build an interactive Streamlit dashboard.
- Add dynamic date filtering.
- Add more customer and product insights.
- Connect to a database.
- Support larger real-world datasets.

## Author

Developed as a Python Data Analysis project.

## License

This project is available for educational and learning purposes.