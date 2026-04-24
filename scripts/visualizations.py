import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# Set style
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (10, 6)


def create_goal_histogram(df, output_path=None):
    """
    Create histogram of total goals per match.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Football results dataset with total_goals column
    output_path : str, optional
        Path to save figure
    """
    if 'total_goals' not in df.columns:
        df['total_goals'] = df['home_score'] + df['away_score']
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    df['total_goals'].hist(bins=15, ax=ax, edgecolor='black', color='steelblue')
    ax.set_xlabel('Total Goals per Match', fontsize=12)
    ax.set_ylabel('Frequency', fontsize=12)
    ax.set_title('Distribution of Total Goals Per Match', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    
    # Add statistics
    mean_goals = df['total_goals'].mean()
    median_goals = df['total_goals'].median()
    ax.axvline(mean_goals, color='red', linestyle='--', linewidth=2, label=f'Mean: {mean_goals:.2f}')
    ax.axvline(median_goals, color='green', linestyle='--', linewidth=2, label=f'Median: {median_goals:.0f}')
    ax.legend()
    
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.tight_layout()
    plt.show()
    
    return fig


def create_match_outcome_chart(df, output_path=None):
    """
    Create bar chart of match outcomes.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Football results dataset with result column
    output_path : str, optional
        Path to save figure
    """
    if 'result' not in df.columns:
        def match_result(row):
            if row['home_score'] > row['away_score']:
                return 'Home Win'
            elif row['home_score'] < row['away_score']:
                return 'Away Win'
            else:
                return 'Draw'
        df['result'] = df.apply(match_result, axis=1)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    result_counts = df['result'].value_counts()
    colors = ['#2ecc71', '#e74c3c', '#95a5a6']  # Green, Red, Gray
    
    # Bar chart
    result_counts.plot(kind='bar', ax=ax1, color=colors, edgecolor='black')
    ax1.set_xlabel('Match Result', fontsize=12)
    ax1.set_ylabel('Count', fontsize=12)
    ax1.set_title('Distribution of Match Outcomes', fontsize=14, fontweight='bold')
    ax1.set_xticklabels(ax1.get_xticklabels(), rotation=45)
    ax1.grid(True, alpha=0.3, axis='y')
    
    # Add count labels on bars
    for container in ax1.containers:
        ax1.bar_label(container, fontsize=10)
    
    # Pie chart
    result_percentages = (result_counts / len(df)) * 100
    wedges, texts, autotexts = ax2.pie(result_counts, labels=result_counts.index, 
                                         autopct='%1.1f%%', colors=colors, startangle=90)
    ax2.set_title('Match Outcome Proportions', fontsize=14, fontweight='bold')
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(11)
    
    fig.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.show()
    
    return fig


def create_top_teams_chart(df, top_n=10, output_path=None):
    """
    Create bar chart of top teams by total wins.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Football results dataset with result column
    top_n : int
        Number of top teams to display
    output_path : str, optional
        Path to save figure
    """
    if 'result' not in df.columns:
        def match_result(row):
            if row['home_score'] > row['away_score']:
                return 'Home Win'
            elif row['home_score'] < row['away_score']:
                return 'Away Win'
            else:
                return 'Draw'
        df['result'] = df.apply(match_result, axis=1)
    
    # Calculate wins
    home_team_wins = df[df['result'] == 'Home Win']['home_team'].value_counts()
    away_team_wins = df[df['result'] == 'Away Win']['away_team'].value_counts()
    
    # Combine wins
    all_teams = set(home_team_wins.index.tolist() + away_team_wins.index.tolist())
    total_wins = {}
    
    for team in all_teams:
        home_w = home_team_wins.get(team, 0)
        away_w = away_team_wins.get(team, 0)
        total_wins[team] = home_w + away_w
    
    # Sort and get top N
    total_wins_sorted = sorted(total_wins.items(), key=lambda x: x[1], reverse=True)[:top_n]
    teams = [t[0] for t in total_wins_sorted]
    wins = [t[1] for t in total_wins_sorted]
    
    fig, ax = plt.subplots(figsize=(12, 7))
    
    bars = ax.barh(teams, wins, color='steelblue', edgecolor='black')
    ax.set_xlabel('Total Wins', fontsize=12)
    ax.set_ylabel('Country', fontsize=12)
    ax.set_title(f'Top {top_n} Countries by Total Wins', fontsize=14, fontweight='bold')
    ax.invert_yaxis()
    ax.grid(True, alpha=0.3, axis='x')
    
    # Add value labels
    for i, (bar, value) in enumerate(zip(bars, wins)):
        ax.text(value + 5, i, str(value), va='center', fontsize=10, fontweight='bold')
    
    fig.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.show()
    
    return fig


def create_home_advantage_chart(df, output_path=None):
    """
    Create visualization showing home advantage.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Football results dataset
    output_path : str, optional
        Path to save figure
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Home vs Away goals average
    avg_home = df['home_score'].mean()
    avg_away = df['away_score'].mean()
    
    categories = ['Home Team', 'Away Team']
    averages = [avg_home, avg_away]
    colors = ['#2ecc71', '#e74c3c']
    
    bars = ax1.bar(categories, averages, color=colors, edgecolor='black', width=0.6)
    ax1.set_ylabel('Average Goals per Match', fontsize=12)
    ax1.set_title('Home vs Away: Average Goals Scored', fontsize=14, fontweight='bold')
    ax1.set_ylim(0, max(averages) * 1.2)
    ax1.grid(True, alpha=0.3, axis='y')
    
    # Add value labels
    for bar, value in zip(bars, averages):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
                f'{value:.2f}', ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    # Goals distribution comparison
    ax2.hist([df['home_score'], df['away_score']], label=['Home', 'Away'],
            bins=15, edgecolor='black', color=colors, alpha=0.7)
    ax2.set_xlabel('Goals Scored', fontsize=12)
    ax2.set_ylabel('Frequency', fontsize=12)
    ax2.set_title('Distribution of Goals: Home vs Away', fontsize=14, fontweight='bold')
    ax2.legend()
    ax2.grid(True, alpha=0.3, axis='y')
    
    fig.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.show()
    
    return fig


if __name__ == "__main__":
    # Load data
    df = pd.read_csv("../data/results.csv")
    df['date'] = pd.to_datetime(df['date'])
    
    # Create total goals column
    df['total_goals'] = df['home_score'] + df['away_score']
    
    # Create result column
    def match_result(row):
        if row['home_score'] > row['away_score']:
            return 'Home Win'
        elif row['home_score'] < row['away_score']:
            return 'Away Win'
        else:
            return 'Draw'
    
    df['result'] = df.apply(match_result, axis=1)
    
    # Create visualizations
    print("Creating visualizations...")
    
    print("1. Goal distribution histogram...")
    create_goal_histogram(df, output_path="../visualizations/goals_histogram.png")
    
    print("2. Match outcome chart...")
    create_match_outcome_chart(df, output_path="../visualizations/match_outcomes.png")
    
    print("3. Top 10 teams chart...")
    create_top_teams_chart(df, top_n=10, output_path="../visualizations/top_teams.png")
    
    print("4. Home advantage chart...")
    create_home_advantage_chart(df, output_path="../visualizations/home_advantage.png")
    
    print("All visualizations created successfully!")
