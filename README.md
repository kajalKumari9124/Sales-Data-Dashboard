# Sales Data Dashboard

An interactive dashboard setup for analyzing sales data, visualizing trends, and providing actionable business insights.

## Project Structure
- `data_generator.py`: Generates the raw `sales_data.csv` e-commerce dataset.
- `analysis.sql`: Provides analytical SQL queries to extract KPIs and business metrics.
- `sales_data.csv`: (Generated after running the script) The dataset to be imported into Power BI, Excel, or SQL databases.

## Instructions
1. Run the data generator to create the mock dataset:
   ```bash
   python data_generator.py
   ```
2. **For Power BI/Excel:** Import `sales_data.csv` into Power BI or Excel. You can create visuals such as:
   - Sales by Region (Map or Bar Chart)
   - Monthly Sales Trend (Line Chart)
   - Top Products by Revenue (Bar Chart)
3. **For SQL Analysis:** Import the CSV into your preferred SQL database and run the queries in `analysis.sql` to get raw KPI data.
