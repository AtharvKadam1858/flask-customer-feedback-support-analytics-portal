SELECT
    COUNT(*) AS total_tickets,
    SUM(CASE WHEN ticket_status IN ('Resolved', 'Closed') THEN 1 ELSE 0 END) AS resolved_tickets,
    SUM(CASE WHEN ticket_status IN ('Open', 'In Progress') THEN 1 ELSE 0 END) AS pending_tickets,
    ROUND(AVG(customer_rating), 2) AS average_customer_rating,
    ROUND(AVG(resolution_days), 2) AS average_resolution_days
FROM support_tickets;

SELECT
    strftime('%Y-%m', created_date) AS month,
    COUNT(*) AS ticket_count,
    SUM(CASE WHEN ticket_status IN ('Resolved', 'Closed') THEN 1 ELSE 0 END) AS resolved_tickets
FROM support_tickets
GROUP BY strftime('%Y-%m', created_date)
ORDER BY month;