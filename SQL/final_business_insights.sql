
-- Overall business performance

SELECT
COUNT(DISTINCT invoiceno) AS TotalOrders,
COUNT(DISTINCT customerid) AS UniqueCustomers,
COUNT(DISTINCT stockcode) AS UniqueProducts,
SUM(quantity) AS TotalQuantitySold,
ROUND(SUM(sales_amount),2) AS TotalRevenue

FROM dbo.online_retail_cleaned
WHERE transaction_type = 'Sale';

-- Monthly sales performance

SELECT
FORMAT(invoicedate, 'yyyy-MM') AS SalesMonth,
COUNT(DISTINCT invoiceno) AS TotalOrders,
ROUND(SUM(sales_amount),2) AS Revenue
FROM dbo.online_retail_cleaned
WHERE transaction_type = 'Sale'
GROUP BY FORMAT(invoicedate, 'yyyy-MM')
ORDER BY SalesMonth;

-- Return and cancellation analysis

SELECT
transaction_type,
COUNT(*) AS TotalTransactions,
SUM(quantity) AS TotalQuantity,
ROUND(SUM(sales_amount),2) AS TotalRevenue
FROM dbo.online_retail_cleaned
GROUP BY transaction_type;
