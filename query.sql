
SELECT 
    DATE_FORMAT(InvoiceDate, '%Y-%m') AS month,
    SUM(Total) AS revenue
FROM invoice
GROUP BY month
ORDER BY month;