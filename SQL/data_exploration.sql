USE ecommerce_analytics;
GO

SELECT
    COLUMN_NAME,
    DATA_TYPE,
    IS_NULLABLE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'online_retail'
ORDER BY ORDINAL_POSITION;

SELECT COUNT(*) AS TotalRecords
FROM online_retail;

USE ecommerce_analytics;
GO

ALTER TABLE dbo.online_retail
ALTER COLUMN quantity INT NULL;
GO

SELECT COUNT(*) AS TotalRecords
FROM dbo.online_retail_cleaned;
USE ecommerce_analytics;
GO

SELECT TOP 10*
FROM dbo.online_retail_cleaned;

SELECT COUNT(*) AS MissingcustomerIDs
FROM dbo.online_retail_cleaned
WHERE customerid IS NULL;

SELECT COUNT(*) AS TotalTransactions,
COUNT(DISTINCT invoiceno) AS TotalInvoices,
COUNT(DISTINCT customerid) AS UniqueCustomers,
COUNT(DISTINCT stockcode) AS UniqueProducts,
COUNT(DISTINCT country) AS Uniquecountries
FROM dbo.online_retail_cleaned;
