import os
import sqlite3
from pathlib import Path

import pandas as pd
from flask import Flask, jsonify, render_template, send_file

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "customer_support_analytics.db"
REPORT_PATH = BASE_DIR / "reports" / "customer_support_analytics_report.csv"


def get_connection():
    return sqlite3.connect(DB_PATH)


def load_ticket_data():
    conn = get_connection()

    query = """
    SELECT
        t.ticket_id,
        t.created_date,
        t.issue_category,
        t.priority,
        t.ticket_status,
        t.sentiment,
        t.customer_rating,
        t.resolution_days,
        c.customer_name,
        c.city,
        c.state,
        a.agent_name,
        a.team,
        a.experience_years
    FROM support_tickets t
    JOIN customers c ON t.customer_id = c.customer_id
    JOIN support_agents a ON t.agent_id = a.agent_id;
    """

    df = pd.read_sql_query(query, conn)
    conn.close()

    df["created_date"] = pd.to_datetime(df["created_date"])
    df["month"] = df["created_date"].dt.to_period("M").astype(str)

    return df


@app.route("/")
def dashboard():
    df = load_ticket_data()

    total_tickets = int(len(df))
    resolved_tickets = int(
        df[df["ticket_status"].isin(["Resolved", "Closed"])].shape[0]
    )
    pending_tickets = int(
        df[df["ticket_status"].isin(["Open", "In Progress"])].shape[0]
    )
    average_rating = round(df["customer_rating"].mean(), 2)
    average_resolution_days = round(df["resolution_days"].dropna().mean(), 2)

    kpis = {
        "total_tickets": total_tickets,
        "resolved_tickets": resolved_tickets,
        "pending_tickets": pending_tickets,
        "average_rating": average_rating,
        "average_resolution_days": average_resolution_days
    }

    monthly = (
        df.groupby("month", as_index=False)
        .agg(
            ticket_count=("ticket_id", "count"),
            resolved_tickets=(
                "ticket_status",
                lambda x: x.isin(["Resolved", "Closed"]).sum()
            )
        )
    )

    category = (
        df.groupby("issue_category", as_index=False)
        .agg(
            ticket_count=("ticket_id", "count"),
            average_rating=("customer_rating", "mean"),
            average_resolution_days=("resolution_days", "mean")
        )
        .sort_values("ticket_count", ascending=False)
    )

    agent_performance = (
        df.groupby(["agent_name", "team"], as_index=False)
        .agg(
            assigned_tickets=("ticket_id", "count"),
            resolved_tickets=(
                "ticket_status",
                lambda x: x.isin(["Resolved", "Closed"]).sum()
            ),
            average_rating=("customer_rating", "mean")
        )
        .sort_values(
            ["resolved_tickets", "average_rating"],
            ascending=[False, False]
        )
        .head(10)
    )

    sentiment = (
        df.groupby("sentiment", as_index=False)
        .agg(
            ticket_count=("ticket_id", "count"),
            average_rating=("customer_rating", "mean")
        )
    )

    priority = (
        df.groupby("priority", as_index=False)
        .agg(
            ticket_count=("ticket_id", "count"),
            pending_tickets=(
                "ticket_status",
                lambda x: x.isin(["Open", "In Progress"]).sum()
            )
        )
    )

    return render_template(
        "dashboard.html",
        kpis=kpis,
        monthly=monthly.to_dict(orient="records"),
        category=category.to_dict(orient="records"),
        agent_performance=agent_performance.to_dict(orient="records"),
        sentiment=sentiment.to_dict(orient="records"),
        priority=priority.to_dict(orient="records")
    )


@app.route("/reports")
def reports():
    df = load_ticket_data()

    os.makedirs(BASE_DIR / "reports", exist_ok=True)
    df.to_csv(REPORT_PATH, index=False)

    category_summary = (
        df.groupby("issue_category", as_index=False)
        .agg(
            total_tickets=("ticket_id", "count"),
            average_rating=("customer_rating", "mean"),
            average_resolution_days=("resolution_days", "mean")
        )
        .sort_values("total_tickets", ascending=False)
    )

    return render_template(
        "reports.html",
        summary=category_summary.to_dict(orient="records")
    )


@app.route("/download-report")
def download_report():
    df = load_ticket_data()

    os.makedirs(BASE_DIR / "reports", exist_ok=True)
    df.to_csv(REPORT_PATH, index=False)

    return send_file(REPORT_PATH, as_attachment=True)


@app.route("/api")
def api_docs():
    return render_template("api_docs.html")


@app.route("/api/kpis")
def api_kpis():
    df = load_ticket_data()

    return jsonify({
        "total_tickets": int(len(df)),
        "resolved_tickets": int(
            df[df["ticket_status"].isin(["Resolved", "Closed"])].shape[0]
        ),
        "pending_tickets": int(
            df[df["ticket_status"].isin(["Open", "In Progress"])].shape[0]
        ),
        "average_customer_rating": round(df["customer_rating"].mean(), 2),
        "average_resolution_days": round(
            df["resolution_days"].dropna().mean(), 2
        )
    })


@app.route("/api/monthly-tickets")
def api_monthly_tickets():
    df = load_ticket_data()

    monthly = (
        df.groupby("month", as_index=False)
        .agg(
            ticket_count=("ticket_id", "count"),
            resolved_tickets=(
                "ticket_status",
                lambda x: x.isin(["Resolved", "Closed"]).sum()
            )
        )
    )

    return jsonify(monthly.to_dict(orient="records"))


@app.route("/api/category-analysis")
def api_category_analysis():
    df = load_ticket_data()

    category = (
        df.groupby("issue_category", as_index=False)
        .agg(
            ticket_count=("ticket_id", "count"),
            average_rating=("customer_rating", "mean"),
            average_resolution_days=("resolution_days", "mean")
        )
        .sort_values("ticket_count", ascending=False)
    )

    return jsonify(category.to_dict(orient="records"))


@app.route("/api/agent-performance")
def api_agent_performance():
    df = load_ticket_data()

    agent_performance = (
        df.groupby(["agent_name", "team"], as_index=False)
        .agg(
            assigned_tickets=("ticket_id", "count"),
            resolved_tickets=(
                "ticket_status",
                lambda x: x.isin(["Resolved", "Closed"]).sum()
            ),
            average_rating=("customer_rating", "mean"),
            average_resolution_days=("resolution_days", "mean")
        )
        .sort_values(
            ["resolved_tickets", "average_rating"],
            ascending=[False, False]
        )
    )

    return jsonify(agent_performance.to_dict(orient="records"))


@app.errorhandler(404)
def page_not_found(error):
    return render_template("error.html"), 404


if __name__ == "__main__":
    app.run(debug=True)