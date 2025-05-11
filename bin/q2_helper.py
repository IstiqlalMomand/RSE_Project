

"""
q2_helper.py
===============
Helper functions for Question 2: Most and least popular fields of study by student count (WT 2023/24).
"""

import os
from typing import Optional

import pandas as pd
import matplotlib.pyplot as plt


def load_field_students(csv_path: Optional[str] = None) -> pd.DataFrame:
    """
    Load and clean the fields-of-study data from CSV.
    If csv_path is not provided, defaults to '../data/21311-0003_en.csv' relative to this file.
    """
    if csv_path is None:
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
        csv_path = os.path.join(base_dir, "21311-0003_en.csv")

    df = pd.read_csv(csv_path, delimiter=';', skiprows=6, encoding='utf-8')
    df = df.rename(columns={'Unnamed: 2': 'Field', 'Total': 'Total Students'})
    df = df[['Field', 'Total Students']].dropna()
    df['Total Students'] = pd.to_numeric(df['Total Students'], errors='coerce')
    df = df.dropna().reset_index(drop=True)
    return df


def plot_top_fields(
    df: pd.DataFrame,
    top_n: int = 10,
    save_path: Optional[str] = None,
    *,
    ax: Optional[plt.Axes] = None
) -> plt.Axes:
    """
    Plot the top N fields of study as a horizontal bar chart.
    Returns the Axes object for further customization.
    If save_path is provided, saves the figure to that path.
    """
    top_fields = df.sort_values('Total Students', ascending=False).head(top_n)

    # Ensure figure exists or create new one
    if ax is None:
        fig, ax = plt.subplots(figsize=(12, 6))
    else:
        fig = ax.figure

    # Horizontal bar chart of top fields
    ax.barh(top_fields['Field'][::-1], top_fields['Total Students'][::-1])
    ax.set_xlabel('Number of Students')
    ax.set_title(f'Top {top_n} Most Popular Fields of Study in WT 2023/24')

    fig.tight_layout()

    if save_path:
        fig.savefig(save_path)

    return ax


def plot_bottom_fields(
    df: pd.DataFrame,
    bottom_n: int = 10,
    save_path: Optional[str] = None,
    *,
    ax: Optional[plt.Axes] = None
) -> plt.Axes:
    """
    Plot the bottom N fields of study as a horizontal bar chart (lowest enrollment).
    Returns the Axes object for further customization.
    If save_path is provided, saves the figure to that path.
    """
    bottom_fields = df.sort_values('Total Students', ascending=True).head(bottom_n)

    # Ensure figure exists or create new one
    if ax is None:
        fig, ax = plt.subplots(figsize=(12, 6))
    else:
        fig = ax.figure

    # Horizontal bar chart of bottom fields
    ax.barh(bottom_fields['Field'][::-1], bottom_fields['Total Students'][::-1])
    ax.set_xlabel('Number of Students')
    ax.set_title(f'Top {bottom_n} Fields with Lowest Enrollment in WT 2023/24')

    fig.tight_layout()

    if save_path:
        fig.savefig(save_path)

    return ax
