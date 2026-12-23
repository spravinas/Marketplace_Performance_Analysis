USE marketplace_analysis;
SHOW TABLES;
SELECT COUNT(*) AS Total_Records FROM marketplace_sales;
SELECT * FROM marketplace_sales LIMIT 10;
SELECT ROUND(SUM(Revenue), 2) AS Total_Revenue FROM marketplace_sales;
SELECT
    Marketplace,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM marketplace_sales
GROUP BY Marketplace
ORDER BY Total_Revenue DESC;
SELECT
    Marketplace,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM marketplace_sales
GROUP BY Marketplace
ORDER BY Total_Profit DESC;
SELECT
    Marketplace,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM marketplace_sales
GROUP BY Marketplace
ORDER BY Total_Orders DESC;
SELECT
    Category,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM marketplace_sales
GROUP BY Category
ORDER BY Total_Revenue DESC;
SELECT
    YEAR(Order_Date) AS Order_Year,
    MONTH(Order_Date) AS Order_Month,
    MONTHNAME(Order_Date) AS Month_Name,
    ROUND(SUM(Revenue), 2) AS Monthly_Revenue
FROM marketplace_sales
GROUP BY
    YEAR(Order_Date),
    MONTH(Order_Date),
    MONTHNAME(Order_Date)
ORDER BY Order_Year, Order_Month;
SELECT
    Order_Status,
    COUNT(*) AS Total_Orders
FROM marketplace_sales
GROUP BY Order_Status
ORDER BY Total_Orders DESC;
SELECT
    Region,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM marketplace_sales
GROUP BY Region
ORDER BY Total_Revenue DESC;
SELECT
    Product_Name,
    SUM(Quantity) AS Total_Quantity,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM marketplace_sales
GROUP BY Product_Name
ORDER BY Total_Quantity DESC
LIMIT 10;