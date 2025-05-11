

"""
q3_helper.py
===============
Helper functions for Question 3: international students by state (1998–2024).
"""

import os
from typing import List, Optional

import pandas as pd
import matplotlib.pyplot as plt


def load_international_students(
    csv_path: Optional[str] = None
) -> pd.DataFrame:
    """
    Load and preprocess the international student data.
    If csv_path is not provided, defaults to '../data/21311-0005_en.csv' relative to this file.
    Returns a DataFrame with columns: state, semester, f_total, year.
    """
    if csv_path is None:
        base_dir = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "data")
        )
        csv_path = os.path.join(base_dir, "21311-0005_en.csv")

    # Load CSV, skip multi-line header, assign column names
    cols = [
        'state', 'semester',
        'g_male', 'flag1', 'g_female', 'flag2', 'g_total', 'flag3',
        'f_male', 'flag4', 'f_female', 'flag5', 'f_total', 'flag6',
        't_male', 'flag7', 't_female', 'flag8', 't_total', 'flag9'
    ]
    df = pd.read_csv(
        csv_path,
        sep=';',
        skiprows=6,
        header=None,
        names=cols,
        dtype=str,
        encoding='utf-8'
    )

    # Carry forward blank state names
    df['state'] = df['state'].replace('', pd.NA).ffill()

    # Convert foreign students total to numeric
    df['f_total'] = pd.to_numeric(df['f_total'], errors='coerce')

    # Extract 4-digit year from semester, drop non-matches
    df['year_str'] = df['semester'].str.extract(r'(\d{4})')[0]
    df = df[df['year_str'].notna()].copy()
    df['year'] = df['year_str'].astype(int)

    # Keep only years 1998 through 2024
    df = df[df['year'].between(1998, 2024)]

    return df[['state', 'semester', 'f_total', 'year']]


def get_top_states(
    df: pd.DataFrame,
    top_n: int = 5
) -> List[str]:
    """
    Return the list of top N states by cumulative international students.
    """
    top_series = (
        df.groupby('state')['f_total']
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
    )
    return top_series.index.tolist()


def pivot_by_year(
    df: pd.DataFrame,
    states: List[str]
) -> pd.DataFrame:
    """
    Pivot the DataFrame to have index=year and columns=state for the given states.
    Values are the sum of f_total.
    """
    pivot = df.pivot_table(
        index='year',
        columns='state',
        values='f_total',
        aggfunc='sum'
    )
    return pivot[states]


def plot_states_time_series(
    pivot_df: pd.DataFrame,
    states: List[str],
    save_path: Optional[str] = None,
    *,
    ax: Optional[plt.Axes] = None
) -> plt.Axes:
    """
    Plot time series of international students for the specified states.
    If save_path is provided, saves the figure to that path.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=(12, 8))
    else:
        fig = ax.figure

    for state in states:
        ax.plot(pivot_df.index, pivot_df[state], marker='o', label=state)

    ax.set_title('International Students by State (1998–2024)')
    ax.set_xlabel('Year')
    ax.set_ylabel('Number of International Students')
    ax.set_xticks(range(1998, 2025, 2))
    ax.tick_params(axis='x', rotation=45)
    ax.legend()
    ax.grid(True)
    fig.tight_layout()

    if save_path:
        fig.savefig(save_path)

    return ax
