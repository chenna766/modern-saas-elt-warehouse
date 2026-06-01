from faker import Faker
import pandas as pd
import random
import json
from datetime import datetime, timedelta
from pathlib import Path

fake = Faker()

# -----------------------------
# Project Paths
# -----------------------------

BASE_PATH = Path("data/raw")

CUSTOMERS_PATH = BASE_PATH / "customers" / "customers.csv"
PLANS_PATH = BASE_PATH / "subscription_plans" / "subscription_plans.csv"
SUBSCRIPTIONS_PATH = BASE_PATH / "subscriptions" / "subscriptions.csv"
PAYMENTS_PATH = BASE_PATH / "payments" / "payments.csv"
PRODUCT_EVENTS_PATH = BASE_PATH / "product_events" / "product_events.json"
SUPPORT_TICKETS_PATH = BASE_PATH / "support_tickets" / "support_tickets.csv"

# -----------------------------
# Configuration
# -----------------------------

NUM_CUSTOMERS = 5000
NUM_SUBSCRIPTIONS = 7000
NUM_PAYMENTS = 30000
NUM_EVENTS = 100000
NUM_TICKETS = 5000

# -----------------------------
# Subscription Plans
# -----------------------------

plans = [
    {
        "plan_id": "PLAN_BASIC",
        "plan_name": "Basic",
        "monthly_price": 29,
        "billing_cycle": "monthly",
        "max_users": 5
    },
    {
        "plan_id": "PLAN_PRO",
        "plan_name": "Pro",
        "monthly_price": 99,
        "billing_cycle": "monthly",
        "max_users": 25
    },
    {
        "plan_id": "PLAN_ENTERPRISE",
        "plan_name": "Enterprise",
        "monthly_price": 499,
        "billing_cycle": "monthly",
        "max_users": 100
    }
]

plans_df = pd.DataFrame(plans)
plans_df.to_csv(PLANS_PATH, index=False)

print("subscription_plans.csv generated")

# -----------------------------
# Customers
# -----------------------------

customers = []

for i in range(NUM_CUSTOMERS):
    customers.append({
        "customer_id": f"CUST_{1000+i}",
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "email": fake.email(),
        "country": fake.country(),
        "signup_date": fake.date_time_between(start_date='-2y', end_date='now'),
        "acquisition_channel": random.choice([
            "google_ads",
            "linkedin",
            "organic",
            "youtube",
            "referral"
        ]),
        "account_status": random.choice([
            "active",
            "inactive",
            "churned"
        ])
    })

customers_df = pd.DataFrame(customers)
customers_df.to_csv(CUSTOMERS_PATH, index=False)

print("customers.csv generated")

# -----------------------------
# Subscriptions
# -----------------------------

subscriptions = []

for i in range(NUM_SUBSCRIPTIONS):
    customer = random.choice(customers)

    start_date = fake.date_time_between(
        start_date='-2y',
        end_date='now'
    )

    subscriptions.append({
        "subscription_id": f"SUB_{10000+i}",
        "customer_id": customer["customer_id"],
        "plan_id": random.choice(plans)["plan_id"],
        "subscription_start": start_date,
        "subscription_end": start_date + timedelta(days=random.randint(30, 365)),
        "subscription_status": random.choice([
            "active",
            "cancelled",
            "paused"
        ]),
        "auto_renew": random.choice([True, False])
    })

subscriptions_df = pd.DataFrame(subscriptions)
subscriptions_df.to_csv(SUBSCRIPTIONS_PATH, index=False)

print("subscriptions.csv generated")

# -----------------------------
# Payments
# -----------------------------

payments = []

for i in range(NUM_PAYMENTS):
    subscription = random.choice(subscriptions)

    payments.append({
        "payment_id": f"PAY_{100000+i}",
        "customer_id": subscription["customer_id"],
        "subscription_id": subscription["subscription_id"],
        "payment_date": fake.date_time_between(
            start_date='-2y',
            end_date='now'
        ),
        "amount": random.choice([29, 99, 499]),
        "payment_status": random.choice([
            "success",
            "failed",
            "refunded"
        ]),
        "payment_method": random.choice([
            "credit_card",
            "paypal",
            "bank_transfer"
        ])
    })

payments_df = pd.DataFrame(payments)
payments_df.to_csv(PAYMENTS_PATH, index=False)

print("payments.csv generated")

# -----------------------------
# Product Events JSON
# -----------------------------

events = []

for i in range(NUM_EVENTS):
    customer = random.choice(customers)

    event = {
        "event_id": f"EVT_{1000000+i}",
        "customer_id": customer["customer_id"],
        "event_timestamp": str(
            fake.date_time_between(
                start_date='-1y',
                end_date='now'
            )
        ),
        "event_type": random.choice([
            "login",
            "dashboard_view",
            "feature_used",
            "report_export",
            "api_call"
        ]),
        "device": random.choice([
            "web",
            "mobile",
            "tablet"
        ]),
        "metadata": {
            "feature_name": random.choice([
                "analytics_dashboard",
                "billing_page",
                "user_management",
                "forecast_report"
            ]),
            "duration_seconds": random.randint(5, 300)
        }
    }

    events.append(event)

with open(PRODUCT_EVENTS_PATH, "w") as f:
    for event in events:
        f.write(json.dumps(event) + "\n")

print("product_events.json generated")

# -----------------------------
# Support Tickets
# -----------------------------

tickets = []

for i in range(NUM_TICKETS):
    customer = random.choice(customers)

    tickets.append({
        "ticket_id": f"TICK_{10000+i}",
        "customer_id": customer["customer_id"],
        "created_at": fake.date_time_between(
            start_date='-1y',
            end_date='now'
        ),
        "issue_category": random.choice([
            "billing",
            "technical",
            "feature_request",
            "login_issue"
        ]),
        "priority": random.choice([
            "low",
            "medium",
            "high",
            "critical"
        ]),
        "resolution_status": random.choice([
            "resolved",
            "pending",
            "escalated"
        ])
    })

tickets_df = pd.DataFrame(tickets)
tickets_df.to_csv(SUPPORT_TICKETS_PATH, index=False)

print("support_tickets.csv generated")

print("\nAll datasets generated successfully.")