import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("f1_podiums_1950_2026.csv")

#group by year

champion_season = {}
all_rows = []

for season, season_df in df.groupby("Season"):
    first_half_stats = {}
    driver_stats = {}

    max_round = season_df["Round"].max()
    midpoint = max_round // 2

    first_half = season_df[season_df["Round"] <= midpoint]
    second_half = season_df[season_df["Round"] > midpoint]

    for index, row in first_half.iterrows():
        winner = row["Winner"]
        second = row["Second Place Driver"]
        third = row["Third Place Driver"]

        if winner not in driver_stats:
            driver_stats[winner] = {"wins": 0, "second": 0, "third": 0}

        if winner not in first_half_stats:
            first_half_stats[winner] = {"wins": 0, "second": 0, "third": 0}

        driver_stats[winner]["wins"] += 1
        first_half_stats[winner]["wins"] += 1

    for index, row in second_half.iterrows():
        winner = row["Winner"]
        second = row["Second Place Driver"]
        third = row["Third Place Driver"]

        if winner not in driver_stats:
            driver_stats[winner] = {"wins": 0, "second": 0, "third": 0}
        driver_stats[winner]["wins"] += 1

    temp_champion_name = ""
    temp_champion_wins = 0
    for name, stats in driver_stats.items(): 
        if stats["wins"] >= temp_champion_wins:
            temp_champion_wins = stats["wins"]
            temp_champion_name = name

    champion_season[season] = {"name": temp_champion_name, "wins": temp_champion_wins}

    for name, stats in first_half_stats.items():
        all_rows.append({"season": season, "driver_name": name, "wins": stats["wins"], "second": stats["second"], "third": stats["third"], "is_champion": 1 if champion_season[season]["name"] == name else 0})

print(all_rows[:5])