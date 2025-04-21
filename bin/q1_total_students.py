import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load the file 
file_path = '../data/21311-0001_en.csv'

# Skip first 6 rows that contain metadata
df = pd.read_csv(file_path, delimiter=';', skiprows=6, encoding='utf-8')

# Step 2: Rename columns
df = df.rename(columns={
    'Unnamed: 0': 'Semester',
    'Total': 'Total Students'
})

# Step 3: Keep only relevant columns
df = df[['Semester', 'Total Students']]

# Step 4: Clean up values
df['Semester'] = df['Semester'].str.strip()
df['Total Students'] = pd.to_numeric(df['Total Students'], errors='coerce')
df = df.dropna()

# Step 5: Plot and save as PNG
plt.figure(figsize=(12, 6))
plt.plot(df['Semester'], df['Total Students'], marker='o')
plt.xticks(rotation=45)
plt.title('Total Student Population in Germany (1998–2024)')
plt.xlabel('Semester')
plt.ylabel('Number of Students')
plt.grid(True)
plt.tight_layout()

# === Save the plot ===
plt.savefig('../results/q1_total_students_trend.png')  # or any name you like
plt.show()