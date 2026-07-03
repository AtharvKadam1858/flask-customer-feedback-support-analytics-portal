import os
import random
import pandas as pd
from faker import Faker

fake = Faker("en_IN")
random.seed(42)

os.makedirs("data", exist_ok=True)

cities = ["Pune", "Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Ahmedabad"]
states = ["Maharashtra", "Maharashtra", "Delhi", "Karnataka", "Telangana", "Tamil Nadu", "West Bengal", "Gujarat"]

issue_categories = ["Billing", "Technical Issue", "Delivery", "Product Quality", "Refund", "Account Access"]
sentiments = ["Positive", "Neutral", "Negative"]
priorities = ["Low", "Medium", "High", "Critical"]
statuses = ["Open", "In Progress", "Resolved", "Closed"]

customers = []
agents = []
tickets = []
updates = []

for customer_id in range(1, 601):
    index = random.randrange(len(cities))
    customers.append({
        "customer_id": customer_id,
        "customer_name": fake.name(),
        "email": fake.email(),
        "city": cities[index],
        "state": states[index],
        "signup_date": fake.date_between(start_date="-3y", end_date="-30d")
    })

for agent_id in range(1, 31):
    agents.append({
        "agent_id": agent_id,
        "agent_name": fake.name(),
        "team": random.choice(["L1 Support", "L2 Support", "Billing Team", "Technical Team"]),
        "experience_years": random.randint(1, 8)
    })

for ticket_id in range(1, 2501):
    status = random.choices(statuses, weights=[18, 22, 35, 25])[0]
    priority = random.choices(priorities, weights=[35, 35, 22, 8])[0]
    sentiment = random.choices(sentiments, weights=[28, 37, 35])[0]

    created_date = fake.date_between(start_date="-18m", end_date="today")
    resolution_days = random.randint(1, 14) if status in ["Resolved", "Closed"] else None

    tickets.append({
        "ticket_id": ticket_id,
        "customer_id": random.randint(1, 600),
        "agent_id": random.randint(1, 30),
        "created_date": created_date,
        "issue_category": random.choice(issue_categories),
        "priority": priority,
        "ticket_status": status,
        "sentiment": sentiment,
        "customer_rating": random.randint(1, 5),
        "resolution_days": resolution_days
    })

    for update_no in range(1, random.randint(2, 5)):
        updates.append({
            "update_id": len(updates) + 1,
            "ticket_id": ticket_id,
            "update_date": fake.date_between(start_date=created_date, end_date="today"),
            "update_type": random.choice(["Customer Reply", "Agent Reply", "Status Update", "Escalation"]),
            "notes": fake.sentence()
        })

pd.DataFrame(customers).to_csv("data/customers.csv", index=False)
pd.DataFrame(agents).to_csv("data/support_agents.csv", index=False)
pd.DataFrame(tickets).to_csv("data/support_tickets.csv", index=False)
pd.DataFrame(updates).to_csv("data/ticket_updates.csv", index=False)

print("Customer feedback and support analytics dataset generated successfully.")