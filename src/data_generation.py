import numpy as np
import pandas as pd
import sqlite3
from pathlib import Path


def generate_star_schema(n_facts=50000, seed=42):
    rng = np.random.default_rng(seed)

    # Dimension tables
    dim_time = pd.DataFrame({
        'time_id':    range(1, 1462),
        'date':       pd.date_range('2020-01-01', periods=1461, freq='D'),
    })
    dim_time['year']    = dim_time['date'].dt.year
    dim_time['quarter'] = dim_time['date'].dt.quarter
    dim_time['month']   = dim_time['date'].dt.month
    dim_time['week']    = dim_time['date'].dt.isocalendar().week.astype(int)
    dim_time['weekday'] = dim_time['date'].dt.day_name()
    dim_time['is_weekend'] = dim_time['date'].dt.dayofweek >= 5

    dim_product = pd.DataFrame({
        'product_id':   range(1, 101),
        'product_name': [f'Produit_{i:03d}' for i in range(1, 101)],
        'category':     rng.choice(['Electronique', 'Vetements', 'Alimentation',
                                    'Sport', 'Maison', 'Beaute'], 100),
        'brand':        rng.choice([f'Marque_{c}' for c in 'ABCDE'], 100),
        'unit_cost':    np.clip(rng.lognormal(3.0, 0.8, 100), 2, 200).round(2),
        'unit_price':   np.clip(rng.lognormal(3.5, 0.8, 100), 5, 500).round(2),
        'supplier_id':  rng.integers(1, 21, 100),
    })

    dim_customer = pd.DataFrame({
        'customer_id':  range(1, 2001),
        'segment':      rng.choice(['Or', 'Argent', 'Bronze', 'Prospect'], 2000,
                                   p=[0.10, 0.25, 0.45, 0.20]),
        'region':       rng.choice(['Ile-de-France', 'PACA', 'Grand-Est',
                                    'Auvergne-RA', 'Bretagne', 'Occitanie'], 2000),
        'age_group':    rng.choice(['18-25', '26-35', '36-50', '51-65', '65+'], 2000,
                                   p=[0.15, 0.25, 0.30, 0.20, 0.10]),
    })

    dim_channel = pd.DataFrame({
        'channel_id':   range(1, 6),
        'channel_name': ['E-commerce', 'Magasin', 'Mobile', 'Revendeur', 'B2B'],
        'is_digital':   [True, False, True, False, False],
    })

    # Fact table
    fact_sales = pd.DataFrame({
        'sale_id':     range(1, n_facts + 1),
        'time_id':     rng.integers(1, 1462, n_facts),
        'product_id':  rng.integers(1, 101,  n_facts),
        'customer_id': rng.integers(1, 2001, n_facts),
        'channel_id':  rng.integers(1, 6,    n_facts),
        'quantity':    rng.integers(1, 20,   n_facts),
        'discount_pct': rng.choice([0, 0, 0, 5, 10, 15, 20], n_facts),
    })
    fact_sales = fact_sales.merge(
        dim_product[['product_id', 'unit_price', 'unit_cost']], on='product_id')
    fact_sales['revenue'] = (fact_sales['quantity'] * fact_sales['unit_price']
                             * (1 - fact_sales['discount_pct'] / 100)).round(2)
    fact_sales['cost']    = (fact_sales['quantity'] * fact_sales['unit_cost']).round(2)
    fact_sales['margin']  = (fact_sales['revenue'] - fact_sales['cost']).round(2)
    fact_sales.drop(columns=['unit_price', 'unit_cost'], inplace=True)

    return fact_sales, dim_time, dim_product, dim_customer, dim_channel


def load_or_generate(db_path, seed=42):
    path = Path(db_path)
    if path.exists():
        conn = sqlite3.connect(str(path))
        tables = {}
        for t in ['fact_sales', 'dim_time', 'dim_product', 'dim_customer', 'dim_channel']:
            tables[t] = pd.read_sql(f'SELECT * FROM {t}', conn)
        conn.close()
        return (tables['fact_sales'], tables['dim_time'], tables['dim_product'],
                tables['dim_customer'], tables['dim_channel'])

    result = generate_star_schema(seed=seed)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(path))
    names = ['fact_sales', 'dim_time', 'dim_product', 'dim_customer', 'dim_channel']
    for name, df in zip(names, result):
        df.to_sql(name, conn, if_exists='replace', index=False)
    conn.close()
    return result
