
-- Top 10 customers by revenue

SELECT TOP 10
customerid,
COUNT(DISTINCT invoiceno) AS TotalOrders,
ROUND(SUM(sales_amount),2) AS TotalRevenue

FROM dbo.online_retail_cleaned
WHERE transaction_type = 'sale'
 AND customerid is NOT NULL

 GROUP BY customerid
 ORDER BY TotalRevenue DESC;

 -- Customer purchase frequency

 SELECT
    customerid,
    COUNT(DISTINCT invoiceno) AS TotalOrders,
    SUM(quantity) AS TotalQuantity,
    ROUND(SUM(sales_amount), 2) AS TotalRevenue
FROM dbo.online_retail_cleaned
WHERE transaction_type = 'Sale'
  AND customerid IS NOT NULL
GROUP BY customerid
ORDER BY TotalOrders DESC;

-- Average order value

SELECT
ROUND(SUM(sales_amount)/COUNT(DISTINCT invoiceno),2) AS AverageOrderValue
FROM dbo.online_retail_cleaned
WHERE transaction_type = 'sale';

-- Customer segmentation (RFM preparation)

SELECT TOP 10
customerid,
MAX(invoicedate) AS LastPurchaseDate,
COUNT(DISTINCT invoiceno) AS Frequency,
ROUND(SUM(sales_amount),2) AS MonetaryValue
FROM dbo.online_retail_cleaned
WHERE transaction_type = 'sale'
 AND customerid IS NOT NULL
GROUP BY customerid;

