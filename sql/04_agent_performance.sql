SELECT
    a.agent_id,
    a.agent_name,
    a.team,
    COUNT(t.ticket_id) AS assigned_tickets,
    SUM(CASE WHEN t.ticket_status IN ('Resolved', 'Closed') THEN 1 ELSE 0 END) AS resolved_tickets,
    ROUND(AVG(t.customer_rating), 2) AS average_rating,
    ROUND(AVG(t.resolution_days), 2) AS average_resolution_days
FROM support_agents a
LEFT JOIN support_tickets t ON a.agent_id = t.agent_id
GROUP BY a.agent_id, a.agent_name, a.team
ORDER BY resolved_tickets DESC, average_rating DESC;