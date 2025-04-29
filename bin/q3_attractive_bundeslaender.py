# q3_attractive_bundeslaender.py

import pandas as pd
import matplotlib.pyplot as plt



# ← adjust this to wherever your CSV really lives
CSV_PATH = '../data/21311-0005_en.csv'

# Column names (we only really need state, semester, and f_total)
cols = [
    'state', 'semester',
    'g_male', 'flag1', 'g_female', 'flag2', 'g_total', 'flag3',
    'f_male', 'flag4', 'f_female', 'flag5', 'f_total', 'flag6',
    't_male', 'flag7', 't_female', 'flag8', 't_total', 'flag9'
]

# 1) Load the data, skipping the multi‐line header
df = pd.read_csv(
    CSV_PATH,
    sep=';',
    skiprows=6,
    header=None,
    names=cols,
    dtype=str,
    encoding='utf-8'
)

# 2) Clean & preprocess
#  • carry forward any blank state names
df['state'] = df['state'].replace('', pd.NA).ffill()

#  • convert the “foreign students total” column to numeric
df['f_total'] = pd.to_numeric(df['f_total'], errors='coerce')

#  • extract the 4-digit year from the semester string, drop non-matches
df['year_str'] = df['semester'].str.extract(r'(\d{4})')[0]
df = df[df['year_str'].notna()].copy()
df['year'] = df['year_str'].astype(int)

#  • keep only years 1998 through 2024
df = df[df['year'].between(1998, 2024)]

# 3) Find the top 5 states by cumulative international students
top5 = (
    df
    .groupby('state')['f_total']
    .sum()
    .sort_values(ascending=False)
    .head(5)
)
top5_states = top5.index.tolist()

print("Top 5 states (1998–2024):")
for i, s in enumerate(top5_states, 1):
    print(f"{i}. {s} ({int(top5[s]):,})")

# 4) Pivot the data so each state is a column
pivot = df.pivot_table(
    index='year',
    columns='state',
    values='f_total',
    aggfunc='sum'
)

# 5) Plot the time series for only those top 5 states
plt.figure(figsize=(12, 8))
for state in top5_states:
    plt.plot(pivot.index, pivot[state], marker='o', label=state)

plt.title('International Students by State (1998–2024)')
plt.xlabel('Year')
plt.ylabel('Number of International Students')
plt.xticks(range(1998, 2025, 2), rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig('../results/q3_popular_states.png')
plt.show()