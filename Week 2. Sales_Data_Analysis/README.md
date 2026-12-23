# Sales Data Analysis Using Python

An end-to-end exploratory data analysis (EDA) project analyzing 2026 sales data to uncover monthly trends, top-performing cities, and product volume vs. revenue insights.

## Objectives
- Clean and preprocess raw sales data using **Pandas** (remove duplicates, handle missing values, fix data types)
- Engineer derived features (`Sales`, `Month`, `Month Name`, and `City`)
- Answer core business questions around monthly performance, city-level sales, and top-selling products
- Visualize findings clearly with **Matplotlib**

## Dataset Overview
- **Raw file:** `sales_data.csv` (1,212 rows × 6 columns, including 12 duplicates and missing values in `Quantity Ordered`, `Price Each`, and `Purchase Address`)
- **Cleaned file:** `cleaned_sales_data.csv` (duplicates removed, missing numeric values imputed, missing addresses dropped)
- **Columns:** `Order ID`, `Product`, `Quantity Ordered`, `Price Each`, `Order Date`, `Purchase Address`

## Key Insights
- **Monthly Trend:** Sales peak during the Q4 festive/holiday period (October–December).
- **City Performance:** Major metro hubs lead overall revenue.
- **Product Strategy:** Low-priced accessories (charging cables) lead in **quantity sold**, while high-ticket items (laptops and smartphones) drive **total revenue**.

## Visualizations
### Monthly Sales Revenue
![Monthly Sales](screenshots/monthly_sales.png)

### Sales by City
![Sales by City](screenshots/sales_by_city.png)

### Product Sales Volume vs. Average Price
![Top Products](screenshots/top_products.png)

## Tools Used
- Python
- Pandas & NumPy
- Matplotlib
- Jupyter Notebook / Google Colab

## How to Run
1. Clone this repository.
2. Ensure `sales_data.csv` is in the project folder.
3. Open and run `sales_analysis.ipynb` in Jupyter Notebook or Google Colab.