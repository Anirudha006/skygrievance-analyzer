"""
Source Module: visualization.py
Directory: 03_Source_Code/
Purpose: Generate and save high-resolution publication charts in 04_Visualizations/.
"""

import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Set standard styles
sns.set_theme(style='whitegrid', palette='muted')
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['figure.dpi'] = 300

OUTPUT_DIR = '04_Visualizations'
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_cleaned_data():
    path = os.path.join('01_Dataset', 'cleaned_dataset.csv')
    if not os.path.exists(path):
        from data_preprocessing import preprocess_data
        return preprocess_data()
    return pd.read_csv(path)


def generate_all_visualizations():
    df = load_cleaned_data()
    print(f"[VISUALIZATION] Generating charts from {len(df):,} records...")

    # 1. HISTOGRAMS (histograms.png)
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    airport_counts = df['airport'].value_counts()
    sns.histplot(airport_counts, bins=25, kde=True, ax=axes[0], color='#4F46E5', edgecolor='white')
    axes[0].set_title('Histogram of Complaints per Airport (KDE)', fontsize=12, fontweight='bold')
    axes[0].set_xlabel('Complaint Count')
    axes[0].set_ylabel('Airport Frequency')
    axes[0].axvline(airport_counts.mean(), color='crimson', linestyle='--', label=f"Mean: {airport_counts.mean():.1f}")
    axes[0].axvline(airport_counts.median(), color='darkgreen', linestyle=':', label=f"Median: {airport_counts.median():.1f}")
    axes[0].legend()

    # Histogram of text length
    sns.histplot(df['text_length'], bins=30, kde=True, ax=axes[1], color='#0EA5E9', edgecolor='white')
    axes[1].set_title('Histogram of Complaint Narrative Text Length', fontsize=12, fontweight='bold')
    axes[1].set_xlabel('Character Length')
    axes[1].set_ylabel('Complaint Frequency')
    plt.tight_layout()
    hist_path = os.path.join(OUTPUT_DIR, 'histograms.png')
    plt.savefig(hist_path, bbox_inches='tight')
    plt.close()
    print(f" -> Saved {hist_path}")

    # 2. BOXPLOTS (boxplots.png)
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    sns.boxplot(x=airport_counts, ax=axes[0], color='#0EA5E9', flierprops={'marker':'o', 'markersize':6, 'markerfacecolor':'crimson'})
    axes[0].set_title('Boxplot: Airport Grievance Counts (Outlier Fence)', fontsize=12, fontweight='bold')
    axes[0].set_xlabel('Complaints per Airport')

    # Top 5 airlines complaint volume dispersion
    top_5_air = df['airline'].value_counts().head(5).index
    df_top_air = df[df['airline'].isin(top_5_air)].copy()
    sns.boxplot(data=df_top_air, x='airline', y='text_length', ax=axes[1], hue='airline', palette='Set2', legend=False)
    axes[1].set_title('Boxplot: Grievance Text Length by Top 5 Airlines', fontsize=12, fontweight='bold')
    axes[1].set_xlabel('Airline / Service Entity')
    axes[1].set_ylabel('Complaint Text Length')
    axes[1].tick_params(axis='x', rotation=20)
    plt.tight_layout()
    box_path = os.path.join(OUTPUT_DIR, 'boxplots.png')
    plt.savefig(box_path, bbox_inches='tight')
    plt.close()
    print(f" -> Saved {box_path}")

    # 3. SCATTERPLOTS (scatterplots.png)
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    # Airport complaints vs unique issue types handled
    air_summary = df.groupby('airport').agg({
        'issue_category': ['count', 'nunique']
    })
    air_summary.columns = ['total_complaints', 'unique_issues']
    sns.regplot(data=air_summary, x='total_complaints', y='unique_issues', ax=axes[0],
                scatter_kws={'alpha': 0.7, 'color': '#4F46E5'}, line_kws={'color': 'crimson'})
    axes[0].set_title('Scatter Plot: Complaint Volume vs. Grievance Diversity', fontsize=12, fontweight='bold')
    axes[0].set_xlabel('Total Complaints per Airport')
    axes[0].set_ylabel('Number of Unique Issue Types')

    # Scatter plot: Text Length vs Complaint Count per Airport
    sns.scatterplot(data=df.sample(min(1000, len(df)), random_state=42),
                    x='complaint_count_per_airport', y='text_length', hue='status',
                    palette={'Resolved': '#14B8A6', 'Pending': '#F97316'}, alpha=0.6, ax=axes[1])
    axes[1].set_title('Scatter Plot: Airport Volume vs Narrative Length by Status', fontsize=12, fontweight='bold')
    axes[1].set_xlabel('Airport Complaint Volume')
    axes[1].set_ylabel('Text Length')
    plt.tight_layout()
    scatter_path = os.path.join(OUTPUT_DIR, 'scatterplots.png')
    plt.savefig(scatter_path, bbox_inches='tight')
    plt.close()
    print(f" -> Saved {scatter_path}")

    # 4. CORRELATION HEATMAP (correlation_heatmap.png)
    plt.figure(figsize=(8, 6))
    num_df = df[['complaint_count_per_airport', 'issue_type_share_per_airline', 'text_length', 'resolution_status_flag', 'month']]
    corr = num_df.corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', vmin=-1, vmax=1, fmt='.2f', linewidths=0.5)
    plt.title('Correlation Heatmap of Engineered Numeric Features', fontsize=12, fontweight='bold')
    plt.tight_layout()
    corr_path = os.path.join(OUTPUT_DIR, 'correlation_heatmap.png')
    plt.savefig(corr_path, bbox_inches='tight')
    plt.close()
    print(f" -> Saved {corr_path}")

    # 5. AIRLINE VS ISSUE HEATMAP
    plt.figure(figsize=(10, 6))
    top_8_air = df['airline'].value_counts().head(8).index
    top_8_iss = df['issue_category'].value_counts().head(8).index
    ct = pd.crosstab(df[df['airline'].isin(top_8_air)]['airline'], df[df['issue_category'].isin(top_8_iss)]['issue_category'])
    sns.heatmap(ct, annot=True, fmt='d', cmap='YlGnBu', cbar=True)
    plt.title('Heatmap: Top 8 Airlines vs. Top 8 Issue Categories', fontsize=12, fontweight='bold')
    plt.xlabel('Grievance Category')
    plt.ylabel('Airline / Entity')
    plt.xticks(rotation=35, ha='right')
    plt.tight_layout()
    heat_path = os.path.join(OUTPUT_DIR, 'airline_vs_issue_heatmap.png')
    plt.savefig(heat_path, bbox_inches='tight')
    plt.close()
    print(f" -> Saved {heat_path}")

    # 6. STATUS PIE CHART
    plt.figure(figsize=(6, 6))
    sc = df['status'].value_counts()
    plt.pie(sc, labels=sc.index, autopct='%1.1f%%', colors=['#14B8A6', '#F97316'],
            startangle=90, wedgeprops={'edgecolor': 'white', 'linewidth': 2, 'width': 0.6})
    plt.title('Grievance Resolution Status Distribution', fontsize=12, fontweight='bold')
    plt.tight_layout()
    stat_path = os.path.join(OUTPUT_DIR, 'status_distribution.png')
    plt.savefig(stat_path, bbox_inches='tight')
    plt.close()
    print(f" -> Saved {stat_path}")

    print("[VISUALIZATION] All charts generated successfully.")


if __name__ == '__main__':
    generate_all_visualizations()
