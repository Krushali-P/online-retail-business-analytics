
-- Revenue by country

SELECT
country,
ROUND(SUM(sales_amount),2) AS TotalRevenue
FROM dbo.online_retail_cleaned
WHERE transaction_type = 'sale'
GROUP BY country
ORDER BY TotalRevenue DESC;

-- Orders by country

SELECT
country,
COUNT(DISTINCT invoiceno) AS TotalOrders
FROM dbo.online_retail_cleaned
WHERE transaction_type = 'sale'
GROUP BY country
ORDER BY TotalOrders DESC;

-- Customers by country

SELECT
country,
COUNT(DISTINCT customerid) AS UniqueCustomers
FROM dbo.online_retail_cleaned
WHERE transaction_type = 'sale'
GROUP BY country
ORDER BY UniqueCustomers DESC;

-- Average order value by country

SELECT
country,
ROUND(SUM(sales_amount) * 1.0 /COUNT(DISTINCT invoiceno),2) AS AverageOrderValue
FROM dbo.online_retail_cleaned
WHERE transaction_type = 'sale'
GROUP BY country
ORDER BY AverageOrderValue DESC;