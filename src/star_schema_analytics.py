import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


def run_query(db_path, sql):
    conn = sqlite3.connect(str(db_path))
    df = pd.read_sql(sql, conn)
    conn.close()
    return df


# ── OLAP queries on star schema ──────────────────────────────────────────────

def revenue_by_quarter_channel(db_path):
    sql = """
    SELECT t.year, t.quarter, c.channel_name,
           SUM(f.revenue) AS revenue,
           SUM(f.margin)  AS margin,
           COUNT(*)        AS nb_transactions
    FROM fact_sales f
    JOIN dim_time    t USING (time_id)
    JOIN dim_channel c USING (channel_id)
    GROUP BY t.year, t.quarter, c.channel_name
    ORDER BY t.year, t.quarter
    """
    return run_query(db_path, sql)


def top_categories_by_segment(db_path):
    sql = """
    SELECT cu.segment, p.category,
           SUM(f.revenue) AS revenue,
           SUM(f.margin)  AS margin,
           ROUND(SUM(f.margin)*100.0/SUM(f.revenue),2) AS marge_pct
    FROM fact_sales   f
    JOIN dim_customer cu USING (customer_id)
    JOIN dim_product  p  USING (product_id)
    GROUP BY cu.segment, p.category
    ORDER BY cu.segment, revenue DESC
    """
    return run_query(db_path, sql)


def rolling_revenue_window(db_path):
    sql = """
    WITH daily AS (
        SELECT t.date, SUM(f.revenue) AS rev
        FROM fact_sales f JOIN dim_time t USING(time_id)
        GROUP BY t.date
    )
    SELECT date, rev,
           AVG(rev) OVER (ORDER BY date
                          ROWS BETWEEN 29 PRECEDING AND CURRENT ROW) AS ma_30j,
           SUM(rev) OVER (ORDER BY date
                          ROWS BETWEEN 89 PRECEDING AND CURRENT ROW) AS cumul_90j
    FROM daily
    ORDER BY date
    """
    return run_query(db_path, sql)


def cohort_analysis(db_path):
    sql = """
    WITH first_purchase AS (
        SELECT customer_id,
               MIN(t.year * 100 + t.month) AS cohort_month
        FROM fact_sales f JOIN dim_time t USING(time_id)
        GROUP BY customer_id
    ),
    tagged AS (
        SELECT f.customer_id, t.year * 100 + t.month AS order_month,
               fp.cohort_month
        FROM fact_sales f
        JOIN dim_time t USING(time_id)
        JOIN first_purchase fp ON f.customer_id = fp.customer_id
    )
    SELECT cohort_month, order_month,
           COUNT(DISTINCT customer_id) AS active_customers,
           SUM(1)                      AS nb_orders
    FROM tagged
    GROUP BY cohort_month, order_month
    ORDER BY cohort_month, order_month
    """
    return run_query(db_path, sql)


def region_performance(db_path):
    sql = """
    SELECT cu.region, t.year,
           SUM(f.revenue)              AS revenue,
           COUNT(DISTINCT f.customer_id) AS nb_clients,
           ROUND(SUM(f.revenue)/COUNT(DISTINCT f.customer_id), 2) AS rev_per_client
    FROM fact_sales f
    JOIN dim_customer cu USING (customer_id)
    JOIN dim_time t USING (time_id)
    GROUP BY cu.region, t.year
    ORDER BY revenue DESC
    """
    return run_query(db_path, sql)


def plot_star_dashboard(db_path):
    fig, axes = plt.subplots(2, 2, figsize=(15, 9))

    # 1. Revenue by channel and year
    rc = revenue_by_quarter_channel(db_path)
    pivot_ch = rc.groupby(['year', 'channel_name'])['revenue'].sum().unstack(fill_value=0) / 1000
    pivot_ch.plot(kind='bar', ax=axes[0, 0], colormap='tab10', edgecolor='white')
    axes[0, 0].set_title('CA par canal et année (k€)'); axes[0, 0].legend(fontsize=8)
    axes[0, 0].tick_params(axis='x', rotation=0)

    # 2. Margin by segment
    seg_cat = top_categories_by_segment(db_path)
    seg_rev = seg_cat.groupby('segment')['revenue'].sum().sort_values(ascending=False)
    axes[0, 1].bar(seg_rev.index, seg_rev.values / 1000,
                   color=['#2196F3', '#4CAF50', '#FF9800', '#9C27B0'], edgecolor='white')
    axes[0, 1].set_title('CA total par segment client (k€)')

    # 3. Rolling average revenue
    roll = rolling_revenue_window(db_path)
    roll = roll.iloc[30:]
    axes[1, 0].plot(range(len(roll)), roll['rev'] / 1000, alpha=0.4, color='grey', label='Daily')
    axes[1, 0].plot(range(len(roll)), roll['ma_30j'] / 1000, color='#F44336', lw=2, label='MA 30j')
    axes[1, 0].set_title('CA journalier + moyenne 30j (k€)'); axes[1, 0].legend()

    # 4. Region performance
    reg = region_performance(db_path).groupby('region')['revenue'].sum().sort_values()
    axes[1, 1].barh(reg.index, reg.values / 1000, color='#00BCD4', edgecolor='white')
    axes[1, 1].set_title('CA total par région (k€)')

    plt.suptitle('Dashboard OLAP — Star Schema', fontweight='bold', fontsize=13)
    plt.tight_layout(); plt.show()
