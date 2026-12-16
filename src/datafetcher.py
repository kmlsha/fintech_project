import os
from dotenv import load_dotenv

load_dotenv()
import pandas as pd
from src.config.dbconfig import conn
table_name = os.getenv("table_name", "fintech_savings_dormancy")

cursor = conn.cursor()
cursor.execute(f"SELECT * FROM {table_name}")

df = pd.DataFrame(cursor.fetchall(), columns=[
    'customer_id', 'age', 'region', 'employment_type',
    'annual_income_inr', 'account_tenure_months',
    'app_plan', 'risk_segment', 'monthly_transactions',
    'monthly_spend_inr', 'average_balance_inr',
    'failed_payments_6m', 'support_tickets_6m',
    'days_since_last_login', 'has_savings_goal',
    'auto_save_enabled', 'churn_90d'
])
