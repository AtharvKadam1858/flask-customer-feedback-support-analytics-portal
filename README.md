# Flask Customer Feedback & Support Analytics Portal

An advanced Flask-based customer support analytics application with dashboard pages, downloadable reports, SQLite database integration, and REST API endpoints.

## Project Overview

This project analyzes customer support tickets, customer feedback, sentiment, issue categories, support priorities, resolution performance, and agent performance.

## Features

- Customer support KPI dashboard
- Total tickets, resolved tickets, pending tickets, average rating, and average resolution days
- Monthly ticket trend analysis
- Issue category analysis
- Sentiment analysis
- Priority-wise support analysis
- Agent performance analysis
- Downloadable CSV support report
- REST API endpoints
- API documentation page
- Error handling page

## REST API Endpoints

| Endpoint | Description |
|---|---|
| `/api/kpis` | Returns support KPI summary |
| `/api/monthly-tickets` | Returns monthly ticket trend |
| `/api/category-analysis` | Returns issue category analysis |
| `/api/agent-performance` | Returns support agent performance data |

## Technologies Used

- Python
- Flask
- SQLite
- Pandas
- Faker
- HTML
- CSS
- REST API
- Gunicorn

## How to Run Locally

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python generate_dataset.py
python create_database.py
python app.py