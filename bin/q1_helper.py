"""
q1_helper.py
===============
Helper functions for Question 1: total number of students per semester in
Germany (WT 1998/99 – WT 2023/24).
"""

import os
from typing import Optional

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker


def load_total_students(csv_path: Optional[str] = None) -> pd.DataFrame:
    """
    Load and clean the total students data from CSV.
    If csv_path is not provided, defaults to '../data/21311-0001_en.csv' relative to this file.
    """
    if csv_path is None:
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
        csv_path = os.path.join(base_dir, "21311-0001_en.csv")

    # Read with proper delimiter, skip header rows, and encoding
    df = pd.read_csv(csv_path, delimiter=';', skiprows=6, encoding='utf-8')
    # Rename and select columns
    df = df.rename(columns={'Unnamed: 0': 'Semester', 'Total': 'Total Students'})
    df = df[['Semester', 'Total Students']]
    # Clean data
    df['Semester'] = df['Semester'].str.strip()
    df['Total Students'] = pd.to_numeric(df['Total Students'], errors='coerce')
    df = df.dropna().reset_index(drop=True)
    return df


def plot_total_growth(df: pd.DataFrame, *, ax: Optional[plt.Axes] = None) -> plt.Axes:
    """
    Plot the trend of total students per semester.
    Returns the Axes object for further customization.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=(12, 6))
    else:
        fig = ax.figure

    # Plot using semester labels
    ax.plot(df['Semester'], df['Total Students'], marker='o')

    # Format y-axis in millions
    ax.yaxis.set_major_formatter(
        ticker.FuncFormatter(lambda x, pos: f'{x/1e6:.1f}M')
    )

    # Use a fixed locator then rotate labels
    positions = range(len(df))
    ax.xaxis.set_major_locator(ticker.FixedLocator(positions))
    ax.set_xticklabels(df['Semester'], rotation=45, ha='right')

    # Labels and title
    ax.set_xlabel("Semester")
    ax.set_ylabel("Total Students (in millions)")
    ax.set_title("Total Number of Students in Germany (WT 1998/99 – WT 2023/24)")

    # Grid and layout
    ax.grid(True)
    fig.tight_layout()

    return ax
