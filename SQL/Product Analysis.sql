-- Product Analysis

-- Top 10 best-selling products by quantity

SELECT TOP 10
     stockcode,
     MAX(description) AS ProductName,
     SUM(quantity) AS TotalQuantitySold
FROM dbo.online_retail_cleaned
WHERE transaction_type = 'Sale'
GROUP BY stockcode
ORDER BY TotalQuantitySold DESC;


-- Top 10 best-selling products by revenue

SELECT TOP 10
stockcode,
MAX(description) AS ProductName,
ROUND(SUM(sales_amount),2) AS TotalRevenue

FROM dbo.online_retail_cleaned
WHERE transaction_type = 'sale'
GROUP BY stockcode
ORDER BY TotalRevenue DESC;

-- Products generating the lowest revenue

SELECT TOP 10
stockcode,
MAX(description) AS ProductName,
ROUND(SUM(sales_amount),2) AS TotalRevenue

FROM dbo.online_retail_cleaned
WHERE transaction_type = 'sale'
GROUP BY stockcode
ORDER BY TotalRevenue ASC;