
import pandas as pd
import matplotlib.pyplot as plt

# ← adjust this path to wherever your CSV lives
CSV_PATH = '../data/21311-0003_en.csv'

# 1) Load & preprocess exactly as before
cols = [
    'semester', 'code', 'subject',
    'g_male', 'flag1', 'g_female', 'flag2', 'g_total', 'flag3',
    'f_male', 'flag4', 'f_female', 'flag5', 'f_total', 'flag6',
    't_male', 'flag7', 't_female', 'flag8', 't_total', 'flag9'
]
df = pd.read_csv(
    CSV_PATH, sep=';', skiprows=6, header=None, names=cols,
    dtype=str, encoding='utf-8'
)
# forward-fill the semester label
df['semester'] = df['semester'].replace('', pd.NA).ffill()
# numeric totals
df[['t_male', 't_female', 't_total']] = df[['t_male','t_female','t_total']].apply(pd.to_numeric, errors='coerce')
# extract winter-term start year
df['year_str'] = df['semester'].str.extract(r'(\d{4})')[0]
df = df[df['year_str'].notna()].copy()
df['year'] = df['year_str'].astype(int)

# 2) Filter to the single term 2023/24
df_23 = df[df['semester'].str.contains('WT 2023/24', na=False)]

# 3) Fields of interest
fields = [
    "Physics", "Chemistry", "Biology", "Earth Science", "Astronomy",
    "Mathematics", "Computer Science", "Logic", "Statistics",
    "Molecular Biology", "Microbiology", "Neuroscience", "Zoology",
    "Botany", "Genetics", "Ecology", "Climate Science",
    "Environmental Chemistry", "Conservation Science",
    "Engineering", "Medicine", "Pharmacology"
]

# 4) Build a summary table of male/female counts for each field
records = []
for fld in fields:
    sub = df_23[df_23['subject'].str.contains(fld, case=False, na=False)]
    if sub.empty:
        continue  # skip fields with no data
    records.append({
        'field': fld,
        'male':   int(sub['t_male'].sum()),
        'female': int(sub['t_female'].sum())
    })

summary = pd.DataFrame(records).set_index('field')

# 5) Plot side-by-side bars for 2023/24
plt.figure(figsize=(14, 8))
summary.plot(kind='bar', figsize=(14,8))
plt.title('Male vs Female Students in Selected Science Fields (WT 2023/24)')
plt.xlabel('Field')
plt.ylabel('Number of Students')
plt.xticks(rotation=45, ha='right')
plt.legend(title='')
plt.tight_layout()
plt.savefig('../results/q3_popular_states.png')

plt.show()