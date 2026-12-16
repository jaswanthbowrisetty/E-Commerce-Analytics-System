-- SQLite, execute against powerbi/data/analytics.sqlite after export.
SELECT ROUND(SUM(Revenue),2) AS revenue, COUNT(DISTINCT CustomerID) AS customers,
       COUNT(DISTINCT InvoiceNo) AS orders, ROUND(SUM(Revenue)/NULLIF(COUNT(DISTINCT InvoiceNo),0),2) AS aov FROM Sales;
SELECT substr(Date,1,7) AS month, ROUND(SUM(Revenue),2) AS revenue, COUNT(DISTINCT InvoiceNo) AS orders FROM Sales GROUP BY month ORDER BY month;
SELECT Description, ROUND(SUM(Revenue),2) AS revenue, SUM(Quantity) AS units FROM Sales GROUP BY Description ORDER BY revenue DESC LIMIT 10;
SELECT Country, ROUND(SUM(Revenue),2) AS revenue, COUNT(DISTINCT InvoiceNo) AS orders FROM Sales GROUP BY Country ORDER BY revenue DESC;
SELECT Segment, COUNT(*) AS customers, ROUND(SUM(Monetary),2) AS historical_revenue FROM Customers GROUP BY Segment ORDER BY historical_revenue DESC;
SELECT COUNT(*) AS customers, SUM(CASE WHEN InactivityStatus='Inactive' THEN 1 ELSE 0 END) AS inactive,
       ROUND(100.0*SUM(CASE WHEN InactivityStatus='Inactive' THEN 1 ELSE 0 END)/COUNT(*),2) AS inactive_pct,
       ROUND(100.0*SUM(CASE WHEN PurchaseStatus='Repeat' THEN 1 ELSE 0 END)/COUNT(*),2) AS repeat_pct FROM Customers;
SELECT MonthIndex, SUM(ReturningCustomers) AS observed_returning, SUM(CohortSize) AS eligible_customers,
       ROUND(100.0*SUM(ReturningCustomers)/SUM(CohortSize),2) AS weighted_retention_pct FROM Cohorts GROUP BY MonthIndex ORDER BY MonthIndex;
