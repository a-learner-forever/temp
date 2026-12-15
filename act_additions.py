
# game-stats-analyser.py
# Activity: Gaming Leaderboard Analyser
# Lesson: Introduction to Pandas

import pandas as pd


# PART 1 - Create a Pandas Series of top player scores
print('--- PART 1: Pandas Series ---')

scores = [98500, 87200, 76400, 65100, 54800]

players = pd.Series(
    scores,
    index=['NightWolf', 'StarBlaze', 'PixelKing', 'CyberFox', 'IronStorm']
)

print(players)


# PART 2 - Create a DataFrame of gaming stats
print()
print('--- PART 2: Pandas DataFrame ---')

data = {
    'Player':  ['NightWolf', 'StarBlaze', 'PixelKing', 'CyberFox', 'IronStorm'],
    'Level':   [42, 38, 35, 30, 27],
    'Score':   [98500, 87200, 76400, 65100, 54800],
    'Wins':    [210, 185, 162, 140, 118]
}

df = pd.DataFrame(data)

print(df)


# PART 3 - Access rows using .loc
print()
print('--- PART 3: Accessing Rows ---')

print('Row 0 (top player):')
print(df.loc[0])

print()
print('Rows 2 and 3:')
print(df.loc[2:3])


# PART 4 - Load leaderboard.csv and view the data
print()
print('--- PART 4: Reading a CSV File ---')

full_df = pd.read_csv('leaderboard.csv')

print('First 5 rows (head):')
print(full_df.head())

print()
print('Last 3 rows (tail):')
print(full_df.tail(3))

print()
print('Dataset info:')
print(full_df.info())


# PART 5 - Clean the data
print()
print('--- PART 5: Cleaning Data ---')

print('Rows with missing values removed (dropna):')

# copy() prevents possible SettingWithCopyWarning later
clean_df = full_df.dropna().copy()

print(clean_df.to_string())

print()
print('Missing values filled with 0 (fillna):')

filled_df = full_df.fillna(0)

print(filled_df.to_string())


# ==================================================
# NEW ADDITIONS START HERE
# ==================================================


# PART 6 - Filtering players
print()
print('--- PART 6: Filtering Players ---')

print('Players with scores above 70000:')

high_scorers = clean_df[clean_df['Score'] > 70000]

print(high_scorers.to_string())

print()
print('Players who have won more than 150 games:')

top_winners = clean_df[clean_df['Wins'] > 150]

print(top_winners.to_string())


# PART 7 - Sorting the leaderboard
print()
print('--- PART 7: Sorting Players ---')

print('Players ranked by score (highest first):')

sorted_df = clean_df.sort_values(
    by='Score',
    ascending=False
)

print(sorted_df.to_string())

print()
print('Players ranked by level (lowest first):')

level_df = clean_df.sort_values(
    by='Level',
    ascending=True
)

print(level_df.to_string())


# PART 8 - Adding a calculated column
print()
print('--- PART 8: Wins Per Level ---')

# Calculate how many wins each player has per level
clean_df['Wins_Per_Level'] = (
    clean_df['Wins'] / clean_df['Level']
)

print(
    clean_df[['Player', 'Level', 'Wins', 'Wins_Per_Level']]
    .to_string(index=False)
)


# PART 9 - Statistical analysis
print()
print('--- PART 9: Gaming Statistics ---')

print('Average Score:')
print(clean_df['Score'].mean())

print()
print('Highest Score:')
print(clean_df['Score'].max())

print()
print('Lowest Score:')
print(clean_df['Score'].min())

print()
print('Total Wins by all players:')
print(clean_df['Wins'].sum())

print()
print('Average Player Level:')
print(clean_df['Level'].mean())


# PART 10 - Categorizing players
print()
print('--- PART 10: Player Categories ---')

def get_category(score):

    if score >= 90000:
        return 'Elite'

    elif score >= 70000:
        return 'Pro'

    else:
        return 'Beginner'


clean_df['Category'] = clean_df['Score'].apply(get_category)

print(
    clean_df[['Player', 'Score', 'Category']]
    .to_string(index=False)
)


# PART 11 - Finding category leaders
print()
print('--- PART 11: Finding the Best Players ---')

best_score_player = clean_df.loc[
    clean_df['Score'].idxmax()
]

print('Highest Scoring Player:')
print(best_score_player['Player'])


best_level_player = clean_df.loc[
    clean_df['Level'].idxmax()
]

print()
print('Highest Level Player:')
print(best_level_player['Player'])


best_wins_player = clean_df.loc[
    clean_df['Wins'].idxmax()
]

print()
print('Player with Most Wins:')
print(best_wins_player['Player'])


# PART 12 - Final Gaming Report
print()
print('--- PART 12: GAMING LEADERBOARD REPORT ---')

print('Total Number of Players:', len(clean_df))

print('Total Combined Score:', clean_df['Score'].sum())

print('Average Score:', round(clean_df['Score'].mean(), 2))

print(
    'Top Player:',
    clean_df.loc[clean_df['Score'].idxmax(), 'Player']
)

print()
print('Final Ranked Leaderboard:')

final_leaderboard = clean_df.sort_values(
    by='Score',
    ascending=False
)

print(
    final_leaderboard[
        ['Player', 'Level', 'Score', 'Wins', 'Category']
    ].to_string(index=False)
)

print()
print('Leaderboard Analysis Completed!')
