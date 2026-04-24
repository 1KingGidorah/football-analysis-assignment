import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')


def load_data(filepath):
    """
    Load the football results dataset.
    
    Parameters:
    -----------
    filepath : str
        Path to the CSV file
        
    Returns:
    --------
    pd.DataFrame
        Loaded dataset
    """
    df = pd.read_csv(filepath)
    return df


def basic_exploration(df):
    """
    Perform basic exploration of the dataset.
    
    Questions answered:
    1. How many matches are in the dataset?
    2. What is the earliest and latest year in the data?
    3. How many unique countries are there?
    4. Which team appears most frequently as home team?
    
    Parameters:
    -----------
    df : pd.DataFrame
        Football results dataset
        
    Returns:
    --------
    dict
        Dictionary containing exploration results
    """
    results = {}
    
    # Question 1: Total matches
    total_matches = df.shape[0]
    results['total_matches'] = total_matches
    
    # Question 2: Year range
    df['date'] = pd.to_datetime(df['date'])
    earliest_year = df['date'].dt.year.min()
    latest_year = df['date'].dt.year.max()
    results['earliest_year'] = earliest_year
    results['latest_year'] = latest_year
    
    # Question 3: Unique countries
    home_teams = set(df['home_team'].unique())
    away_teams = set(df['away_team'].unique())
    unique_countries = home_teams.union(away_teams)
    unique_country_count = len(unique_countries)
    results['unique_countries'] = unique_country_count
    results['countries_list'] = sorted(unique_countries)
    
    # Question 4: Most frequent home team
    home_team_counts = df['home_team'].value_counts()
    most_frequent_home_team = home_team_counts.index[0]
    most_frequent_count = home_team_counts.iloc[0]
    results['most_frequent_home_team'] = most_frequent_home_team
    results['most_frequent_home_team_count'] = most_frequent_count
    results['home_team_counts'] = home_team_counts
    
    return results


def goals_analysis(df):
    """
    Analyze goals scored in matches.
    
    Questions answered:
    5. What is the average number of goals per match?
    6. What is the highest scoring match?
    7. Are more goals scored at home or away?
    8. What is the most common total goals value?
    
    Parameters:
    -----------
    df : pd.DataFrame
        Football results dataset
        
    Returns:
    --------
    dict
        Dictionary containing goals analysis results
    """
    # Create total goals column
    df['total_goals'] = df['home_score'] + df['away_score']
    
    results = {}
    
    # Question 5: Average goals per match
    avg_goals = df['total_goals'].mean()
    results['average_goals_per_match'] = avg_goals
    
    # Question 6: Highest scoring match
    max_goals_idx = df['total_goals'].idxmax()
    highest_scoring_match = df.loc[max_goals_idx]
    results['highest_scoring_match'] = highest_scoring_match
    results['max_total_goals'] = highest_scoring_match['total_goals']
    
    # Question 7: Home vs Away goals
    total_home_goals = df['home_score'].sum()
    total_away_goals = df['away_score'].sum()
    avg_home_goals = df['home_score'].mean()
    avg_away_goals = df['away_score'].mean()
    
    results['total_home_goals'] = total_home_goals
    results['total_away_goals'] = total_away_goals
    results['average_home_goals'] = avg_home_goals
    results['average_away_goals'] = avg_away_goals
    results['home_advantage'] = 'Yes' if avg_home_goals > avg_away_goals else 'No'
    
    # Question 8: Most common total goals
    goal_distribution = df['total_goals'].value_counts().sort_index()
    most_common_goals = df['total_goals'].mode()[0]
    most_common_count = goal_distribution[most_common_goals]
    
    results['most_common_total_goals'] = most_common_goals
    results['most_common_count'] = most_common_count
    results['goal_distribution'] = goal_distribution
    
    return results


def match_results_analysis(df):
    """
    Analyze match results (wins, draws, home advantage).
    
    Questions answered:
    9. What percentage of matches are home wins?
    10. Does home advantage exist?
    11. Which country has the most wins historically?
    
    Parameters:
    -----------
    df : pd.DataFrame
        Football results dataset with total_goals column
        
    Returns:
    --------
    dict
        Dictionary containing match results analysis
    """
    # Create match result column
    def match_result(row):
        if row['home_score'] > row['away_score']:
            return 'Home Win'
        elif row['home_score'] < row['away_score']:
            return 'Away Win'
        else:
            return 'Draw'
    
    df['result'] = df.apply(match_result, axis=1)
    
    results = {}
    
    # Question 9: Home wins percentage
    result_counts = df['result'].value_counts()
    home_wins = result_counts.get('Home Win', 0)
    home_win_percentage = (home_wins / len(df)) * 100
    
    results['home_wins'] = home_wins
    results['home_win_percentage'] = home_win_percentage
    results['away_wins'] = result_counts.get('Away Win', 0)
    results['draws'] = result_counts.get('Draw', 0)
    results['result_distribution'] = result_counts
    
    # Question 10: Home advantage
    home_advantage_exists = home_wins > result_counts.get('Away Win', 0)
    results['home_advantage_exists'] = home_advantage_exists
    results['home_vs_away_comparison'] = {
        'Home Wins': home_wins,
        'Away Wins': result_counts.get('Away Win', 0),
        'Draws': result_counts.get('Draw', 0),
        'Home Win %': home_win_percentage,
        'Away Win %': (result_counts.get('Away Win', 0) / len(df)) * 100,
        'Draw %': (result_counts.get('Draw', 0) / len(df)) * 100
    }
    
    # Question 11: Most wins by country
    home_team_wins = df[df['result'] == 'Home Win']['home_team'].value_counts()
    away_team_wins = df[df['result'] == 'Away Win']['away_team'].value_counts()
    
    # Combine wins
    all_teams = set(home_team_wins.index.tolist() + away_team_wins.index.tolist())
    total_wins = {}
    
    for team in all_teams:
        home_w = home_team_wins.get(team, 0)
        away_w = away_team_wins.get(team, 0)
        total_wins[team] = home_w + away_w
    
    # Sort by wins
    total_wins_sorted = sorted(total_wins.items(), key=lambda x: x[1], reverse=True)
    results['total_wins_by_country'] = dict(total_wins_sorted)
    results['most_wins_country'] = total_wins_sorted[0][0] if total_wins_sorted else None
    results['most_wins_count'] = total_wins_sorted[0][1] if total_wins_sorted else 0
    results['top_10_teams_by_wins'] = dict(total_wins_sorted[:10])
    
    return results


def generate_report(df, basic_results, goals_results, match_results):
    """
    Generate a comprehensive analysis report.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Football results dataset
    basic_results : dict
        Basic exploration results
    goals_results : dict
        Goals analysis results
    match_results : dict
        Match results analysis results
    """
    print("\n" + "="*70)
    print("INTERNATIONAL FOOTBALL RESULTS ANALYSIS")
    print("="*70)
    
    print("\n### BASIC EXPLORATION ###\n")
    print(f"1. Total matches in dataset: {basic_results['total_matches']:,}")
    print(f"2. Year range: {basic_results['earliest_year']} - {basic_results['latest_year']}")
    print(f"3. Unique countries: {basic_results['unique_countries']}")
    print(f"4. Most frequent home team: {basic_results['most_frequent_home_team']} "
          f"({basic_results['most_frequent_home_team_count']} matches)")
    
    print("\n### GOALS ANALYSIS ###\n")
    print(f"5. Average goals per match: {goals_results['average_goals_per_match']:.2f}")
    print(f"6. Highest scoring match:")
    highest = goals_results['highest_scoring_match']
    print(f"   {highest['home_team']} {highest['home_score']} - {highest['away_score']} {highest['away_team']}")
    print(f"   Date: {highest['date']} (Total: {highest['total_goals']} goals)")
    print(f"7. Home vs Away goals:")
    print(f"   Home: {goals_results['average_home_goals']:.2f} goals/match (Total: {goals_results['total_home_goals']:,})")
    print(f"   Away: {goals_results['average_away_goals']:.2f} goals/match (Total: {goals_results['total_away_goals']:,})")
    print(f"8. Most common goals value: {goals_results['most_common_total_goals']} "
          f"({goals_results['most_common_count']} matches)")
    
    print("\n### MATCH RESULTS ANALYSIS ###\n")
    print(f"9. Home wins: {match_results['home_wins']:,} ({match_results['home_win_percentage']:.2f}%)")
    print(f"   Away wins: {match_results['away_wins']:,} ({match_results['home_vs_away_comparison']['Away Win %']:.2f}%)")
    print(f"   Draws: {match_results['draws']:,} ({match_results['home_vs_away_comparison']['Draw %']:.2f}%)")
    print(f"10. Home advantage exists: {'YES' if match_results['home_advantage_exists'] else 'NO'}")
    print(f"11. Country with most wins: {match_results['most_wins_country']} "
          f"({match_results['most_wins_count']} wins)")
    
    print("\n### TOP 10 TEAMS BY TOTAL WINS ###\n")
    for i, (team, wins) in enumerate(match_results['top_10_teams_by_wins'].items(), 1):
        print(f"{i:2d}. {team:20s} - {wins:3d} wins")
    
    print("\n" + "="*70)


if __name__ == "__main__":
    print("Loading data...")
    df = load_data("../data/results.csv")
    
    print("Performing basic exploration...")
    basic_results = basic_exploration(df)
    
    print("Analyzing goals...")
    goals_results = goals_analysis(df)
    
    print("Analyzing match results...")
    match_results = match_results_analysis(df)
    
    print("Generating report...")
    generate_report(df, basic_results, goals_results, match_results)
