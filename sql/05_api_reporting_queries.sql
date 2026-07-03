-- Ticket data used by API endpoints
SELECT
    t.ticket_id,
    t.created_date,
    c.customer_name,
    c.city,
    c.state,
    a.agent_name,
    a.team,
    t.issue_category,
    t.priority,
    t.ticket_status,
    t.sentiment,
    t.customer_rating,
    t.resolution_days
FROM support_tickets t
JOIN customers c ON t.customer_id = c.customer_id
JOIN support_agents a ON t.agent_id = a.agent_id;

-- Category performance used by API
SELECT
    issue_category,
    COUNT(*) AS ticket_count,
    ROUND(AVG(customer_rating), 2) AS average_rating,
    ROUND(AVG(resolution_days), 2) AS average_resolution_days
FROM support_tickets
GROUP BY issue_category
ORDER BY ticket_count DESC;