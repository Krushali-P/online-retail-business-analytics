-- Overall sales performance

SELECT 
COUNT(DISTINCT invoiceno) AS TotalInvoices, 
COUNT(DISTINCT customerid) AS UniqueCustomers,
COUNT(DISTINCT stockcode) AS UniqueProducts,

SUM(quantity) AS TotalQuantitySold,

ROUND(SUM(sales_amount),2) AS TotalRevenue,
ROUND(AVG(unitprice),2) AS AverageUnitPrice
FROM dbo.online_retail_cleaned
WHERE transaction_type = 'sale';


-- Monthly revenue trend

SELECT
YEAR(invoicedate) AS SalesYear,
MONTH(invoicedate) AS SalesMonth,
ROUND(SUM(sales_amount),2) AS monthlyRevenue

FROM dbo.online_retail_cleaned

WHERE transaction_type = 'sale'

GROUP BY
        YEAR(invoicedate),
        MONTH(invoicedate)
ORDER BY
SalesYear,
SalesMonth;

-- Top 10 products by revenue

SELECT TOP 10
       stockcode,
       MAX(description) AS ProductName,
       SUM(quantity) AS TotalQuantity,
       ROUND(SUM(sales_amount),2) AS TotalRevenue

FROM dbo.online_retail_cleaned

WHERE transaction_type = 'sale'

GROUP BY stockcode
ORDER BY TotalRevenue DESC;