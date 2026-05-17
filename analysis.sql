-- SQL Queries for Sales Data Analysis

-- 1. Total Sales by Region
SELECT 
    Region, 
    SUM(Total_Sales) AS Total_Revenue 
FROM 
    sales_data 
GROUP BY 
    Region 
ORDER BY 
    Total_Revenue DESC;

-- 2. Top Selling Products
SELECT 
    Product, 
    SUM(Quantity) AS Total_Quantity_Sold, 
    SUM(Total_Sales) AS Total_Revenue 
FROM 
    sales_data 
GROUP BY 
    Product 
ORDER BY 
    Total_Quantity_Sold DESC;

-- 3. Monthly Sales Trend
SELECT 
    SUBSTR(Date, 1, 7) AS Month, 
    SUM(Total_Sales) AS Monthly_Revenue 
FROM 
    sales_data 
GROUP BY 
    Month 
ORDER BY 
    Month;

-- 4. Revenue by Category
SELECT 
    Category, 
    SUM(Total_Sales) AS Revenue 
FROM 
    sales_data 
GROUP BY 
    Category 
ORDER BY 
    Revenue DESC;
