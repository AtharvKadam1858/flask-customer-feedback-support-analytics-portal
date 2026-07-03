CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    email TEXT,
    city TEXT,
    state TEXT,
    signup_date DATE
);

CREATE TABLE support_agents (
    agent_id INTEGER PRIMARY KEY,
    agent_name TEXT,
    team TEXT,
    experience_years INTEGER
);

CREATE TABLE support_tickets (
    ticket_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    agent_id INTEGER,
    created_date DATE,
    issue_category TEXT,
    priority TEXT,
    ticket_status TEXT,
    sentiment TEXT,
    customer_rating INTEGER,
    resolution_days INTEGER,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (agent_id) REFERENCES support_agents(agent_id)
);

CREATE TABLE ticket_updates (
    update_id INTEGER PRIMARY KEY,
    ticket_id INTEGER,
    update_date DATE,
    update_type TEXT,
    notes TEXT,
    FOREIGN KEY (ticket_id) REFERENCES support_tickets(ticket_id)
);