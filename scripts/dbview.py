from src.config.dbconfig import conn
from tabulate import tabulate


cursor = conn.cursor()

try:
    cursor.execute("SELECT failed_payments_6m FROM fintech_savings_dormancy LIMIT 25")
    tabular_data = cursor.fetchall()
    headers = [desc[0] for desc in cursor.description]
    print(tabulate(tabular_data, headers=headers, tablefmt='grid'))

    # cursor.execute("""
    #     WITH ranked AS (
    #         SELECT
    #             monthly_spend_inr,
    #             ROW_NUMBER() OVER (ORDER BY monthly_spend_inr) AS rn,
    #             COUNT(*) OVER () AS total_count
    #         FROM fintech_savings_dormancy
    #         WHERE monthly_spend_inr IS NOT NULL
    #     )
    #     SELECT AVG(monthly_spend_inr) AS median_spend
    #     FROM ranked
    #     WHERE rn IN (
    #         FLOOR((total_count + 1) / 2),
    #         FLOOR((total_count + 2) / 2)
    #     )
    # """)

    # cursor.execute("""
    #     UPDATE fintech_savings_dormancy
    #     SET failed_payments_6m = 0
    #     WHERE days_since_last_login IS NULL
    # """)

    # cursor.execute("""
    #     UPDATE fintech_savings_dormancy
    #     SET days_since_last_login = 0
    #     WHERE days_since_last_login IS NULL
    # """)

    # cursor.execute("""
    #     UPDATE fintech_savings_dormancy
    #     SET average_balance_inr = 7431.65
    #     WHERE average_balance_inr IS NULL
    # """)

    # cursor.execute("""
    #     UPDATE fintech_savings_dormancy
    #     SET monthly_spend_inr = 707.52
    #     WHERE monthly_spend_inr IS NULL
    # """)

    # cursor.execute("""
    #     WITH ranked AS (
    #         SELECT
    #             annual_income_inr,
    #             ROW_NUMBER() OVER (ORDER BY annual_income_inr) AS rn,
    #             COUNT(*) OVER () AS total_count
    #         FROM fintech_savings_dormancy
    #         WHERE annual_income_inr IS NOT NULL
    #     )
    #     SELECT AVG(annual_income_inr) AS median_income
    #     FROM ranked
    #     WHERE rn IN (
    #         FLOOR((total_count + 1) / 2),
    #         FLOOR((total_count + 2) / 2)
    #     )
    # """)

    # cursor.execute("""
    #     UPDATE fintech_savings_dormancy
    #     SET annual_income_inr = 52124
    #     WHERE annual_income_inr IS NULL
    # """)

    # cursor.execute("""
    #     SELECT employment_type, COUNT(*) AS frequency
    #     FROM fintech_savings_dormancy
    #     WHERE employment_type IS NOT NULL
    #     GROUP BY employment_type
    #     ORDER BY frequency DESC
    #     LIMIT 1
    # """)

    # cursor.execute("""
    #     UPDATE fintech_savings_dormancy
    #     SET employment_type = 'Salaried'
    #     WHERE employment_type IS NULL
    # """)

    # cursor.execute("""
    #     SELECT app_plan, COUNT(*) AS frequency
    #     FROM fintech_savings_dormancy
    #     WHERE app_plan IS NOT NULL
    #     GROUP BY app_plan
    #     ORDER BY frequency DESC
    #     LIMIT 1
    # """)

    # cursor.execute("""
    #     UPDATE fintech_savings_dormancy
    #     SET app_plan = 'Basic'
    #     WHERE app_plan IS NULL
    # """)

    conn.commit()
    print(f"Updated {cursor.rowcount} rows successfully.")

except Exception as e:
    conn.rollback()
    print(f"Error occurred: {e}")

finally:
    cursor.close()
    conn.close()