SELECT
    sentiment,
    COUNT(*) AS ticket_count,
    ROUND(AVG(customer_rating), 2) AS average_rating
FROM support_tickets
GROUP BY sentiment
ORDER BY ticket_count DESC;

SELECT
    issue_category,
    sentiment,
    COUNT(*) AS ticket_count
FROM support_tickets
GROUP BY issue_category, sentiment
ORDER BY issue_category, ticket_count DESC;

SELECT
    priority,
    COUNT(*) AS ticket_count,
    SUM(CASE WHEN ticket_status IN ('Open', 'In Progress') THEN 1 ELSE 0 END) AS pending_tickets
FROM support_tickets
GROUP BY priority
ORDER BY ticket_count DESC;