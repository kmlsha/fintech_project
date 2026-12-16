import csv
import pymysql

columns = [
    'customer_id', 'age', 'region', 'employment_type', 'annual_income_inr',
    'account_tenure_months', 'app_plan', 'risk_segment', 'monthly_transactions',
    'monthly_spend_inr', 'average_balance_inr', 'failed_payments_6m',
    'support_tickets_6m', 'days_since_last_login', 'has_savings_goal',
    'auto_save_enabled', 'churn_90d'
]

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="fintech"
)

try:
    cursor = conn.cursor()

    with open('fintech_savings_dormancy.csv', 'r', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)

        sql = f"""
            INSERT INTO fintech_savings_dormancy ({', '.join(columns)})
            VALUES ({', '.join(['%s'] * len(columns))})
        """

        data = [[row[col] or None for col in columns] for row in reader]

        cursor.executemany(sql, data)
        conn.commit()

    print(f"Successfully inserted {len(data)} rows!")

except Exception as e:
    conn.rollback()
    print("Error:", e)

finally:
    conn.close()