"""
Synthetic pharmaceutical sales dataset generator
36 months (2023-01 to 2025-12) x 6 product categories x 5 regions
"""
import numpy as np
import pandas as pd

np.random.seed(7)

start = pd.Period('2023-01', freq='M')
months = pd.period_range(start, periods=36, freq='M')

regions = ['North America', 'Europe', 'Latin America', 'Asia Pacific', 'Middle East & Africa']

# category: (base monthly units, unit price, seasonality type, yoy growth rate, marketing sensitivity)
categories = {
    'Cold & Flu Relief':      dict(base=42000, price=8.5,  seasonality='winter', growth=0.02, mkt_sens=0.55),
    'Allergy Relief':         dict(base=30000, price=11.0, seasonality='spring', growth=0.03, mkt_sens=0.45),
    'Pain Relief (OTC)':      dict(base=55000, price=6.0,  seasonality='flat',   growth=0.015, mkt_sens=0.35),
    'Antibiotics (Rx)':       dict(base=21000, price=24.0, seasonality='winter_mild', growth=0.01, mkt_sens=0.20),
    'Diabetes Care':          dict(base=18000, price=45.0, seasonality='flat',   growth=0.06, mkt_sens=0.30),
    'Cardiovascular (Rx)':    dict(base=26000, price=38.0, seasonality='flat',   growth=0.045, mkt_sens=0.25),
}

region_multiplier = {
    'North America': 1.35, 'Europe': 1.10, 'Latin America': 0.55,
    'Asia Pacific': 0.95, 'Middle East & Africa': 0.40,
}

def seasonal_factor(kind, month_num):
    # month_num: 1-12
    if kind == 'winter':
        # Peak Dec-Feb, trough Jun-Aug
        return 1.0 + 0.55 * np.cos((month_num - 1) * (2 * np.pi / 12))
    if kind == 'winter_mild':
        return 1.0 + 0.25 * np.cos((month_num - 1) * (2 * np.pi / 12))
    if kind == 'spring':
        # Peak Apr-May
        return 1.0 + 0.5 * np.cos((month_num - 4) * (2 * np.pi / 12))
    return 1.0  # flat

rows = []
for cat, props in categories.items():
    for region in regions:
        # promotions run randomly ~1 in 6 months per category-region
        promo_months = set(np.random.choice(range(36), size=np.random.randint(3, 7), replace=False))
        for i, m in enumerate(months):
            month_num = m.month
            year_idx = i / 12.0

            trend = (1 + props['growth']) ** year_idx
            season = seasonal_factor(props['seasonality'], month_num)
            noise = np.random.normal(1.0, 0.06)

            is_promo = i in promo_months
            marketing_spend = np.random.uniform(8000, 25000) * region_multiplier[region]
            if is_promo:
                marketing_spend *= np.random.uniform(1.8, 2.6)

            promo_lift = 1.0 + (props['mkt_sens'] * 0.35) if is_promo else 1.0

            base_units = props['base'] * region_multiplier[region]
            units = base_units * trend * season * noise * promo_lift
            units = max(int(units), 0)

            # Slight price drift/inflation over time + minor regional variation
            price = props['price'] * (1 + 0.008 * year_idx) * np.random.normal(1.0, 0.02)
            price = round(price, 2)

            revenue = round(units * price, 2)
            competitor_count = np.random.choice([2, 3, 4, 5, 6], p=[0.1, 0.25, 0.3, 0.2, 0.15])

            rows.append([
                str(m), region, cat, units, price, revenue,
                round(marketing_spend, 2), 'Yes' if is_promo else 'No', competitor_count
            ])

df = pd.DataFrame(rows, columns=[
    'month', 'region', 'product_category', 'units_sold', 'unit_price_usd',
    'revenue_usd', 'marketing_spend_usd', 'promotion_active', 'competitor_count'
])

df = df.sort_values(['month', 'product_category', 'region']).reset_index(drop=True)
df.to_csv('/home/claude/pharma_sales_project/pharma_sales_data.csv', index=False)

print(df.shape)
print(df.head())
print(df['product_category'].unique())
print("Total revenue: ${:,.0f}".format(df['revenue_usd'].sum()))
