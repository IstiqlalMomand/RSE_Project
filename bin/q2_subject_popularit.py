import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv('../data/21311-0003_en.csv', delimiter=';', skiprows=6, encoding='utf-8')

# Clean and rename
df = df.rename(columns={'Unnamed: 2': 'Field', 'Total': 'Total Students'})
df = df[['Field', 'Total Students']].dropna()
df['Total Students'] = pd.to_numeric(df['Total Students'], errors='coerce')
df = df.dropna()

# Top 10 most popular fields
top_fields = df.sort_values('Total Students', ascending=False).head(10)

# Plot
plt.figure(figsize=(12, 6))
plt.barh(top_fields['Field'][::-1], top_fields['Total Students'][::-1])
plt.xlabel('Number of Students')
plt.title('Top 10 Most Popular Fields of Study in WT 2023/24')
plt.tight_layout()

# Save
plt.savefig('../results/q2_top10_subjects_2023.png')
plt.show()