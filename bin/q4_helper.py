

"""
q4_helper.py
===============
Helper functions for Question 4: gender breakdown in selected science fields for WT 2023/24.
"""

import os
from typing import List, Optional

import pandas as pd
import matplotlib.pyplot as plt


# Default fields of interest
DEFAULT_FIELDS = [
    "Physics", "Chemistry", "Biology", "Earth Science", "Astronomy",
    "Mathematics", "Computer Science", "Logic", "Statistics",
    "Molecular Biology", "Microbiology", "Neuroscience", "Zoology",
    "Botany", "Genetics", "Ecology", "Climate Science",
    "Environmental Chemistry", "Conservation Science",
    "Engineering", "Medicine", "Pharmacology"
]


def load_subject_data(csv_path: Optional[str] = None) -> pd.DataFrame:
    """
    Load and preprocess subject-level gender data.
    If csv_path is not provided, defaults to '../data/21311-0003_en.csv'.
    Returns a DataFrame with columns: semester, code, subject, t_male, t_female, year.
    """
    if csv_path is None:
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
        csv_path = os.path.join(base_dir, "21311-0003_en.csv")

    cols = [
        'semester', 'code', 'subject',
        'g_male', 'flag1', 'g_female', 'flag2', 'g_total', 'flag3',
        'f_male', 'flag4', 'f_female', 'flag5', 'f_total', 'flag6',
        't_male', 'flag7', 't_female', 'flag8', 't_total', 'flag9'
    ]
    df = pd.read_csv(
        csv_path, sep=';', skiprows=6, header=None, names=cols,
        dtype=str, encoding='utf-8'
    )

    # Forward-fill semester labels
    df['semester'] = df['semester'].replace('', pd.NA).ffill()

    # Convert totals to numeric
    df[['t_male', 't_female', 't_total']] = df[['t_male', 't_female', 't_total']].apply(
        pd.to_numeric, errors='coerce'
    )

    # Extract year and filter to winter term 2023/24
    df['year_str'] = df['semester'].str.extract(r'(\d{4})')[0]
    df = df[df['year_str'].notna()].copy()
    df['year'] = df['year_str'].astype(int)
    df = df[df['semester'].str.contains('WT 2023/24', na=False)]

    return df[['semester', 'code', 'subject', 't_male', 't_female', 'year']]


def summarize_gender_by_fields(
    df: pd.DataFrame,
    fields: List[str] = DEFAULT_FIELDS
) -> pd.DataFrame:
    """
    Summarize total male and female counts for each field in the given list.
    Returns a DataFrame indexed by field with columns ['male', 'female'].
    """
    records = []
    for fld in fields:
        subset = df[df['subject'].str.contains(fld, case=False, na=False)]
        if subset.empty:
            continue
        records.append({
            'field': fld,
            'male': int(subset['t_male'].sum()),
            'female': int(subset['t_female'].sum())
        })
    summary = pd.DataFrame(records).set_index('field')
    return summary


def plot_gender_comparison(
    summary: pd.DataFrame,
    save_path: Optional[str] = None,
    *,
    ax: Optional[plt.Axes] = None
) -> plt.Axes:
    """
    Plot side-by-side bar chart comparing male vs. female counts per field.
    If save_path is provided, saves the figure to that path.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=(14, 8))
    else:
        fig = ax.figure

    summary.plot(kind='bar', ax=ax)
    ax.set_title('Male vs Female Students in Selected Science Fields (WT 2023/24)')
    ax.set_xlabel('Field')
    ax.set_ylabel('Number of Students')
    ax.tick_params(axis='x', rotation=45, labelsize='small', pad=5)
    ax.legend(title='')
    fig.tight_layout()

    if save_path:
        fig.savefig(save_path)

    return ax
