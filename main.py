import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

df = pd.read_csv("f1_podiums_1950_2026.csv")

#group the winner per year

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
        if second not in driver_stats:
            driver_stats[second] = {"wins": 0, "second": 0, "third": 0}
        if third not in driver_stats:
            driver_stats[third] = {"wins": 0, "second": 0, "third": 0}

        if winner not in first_half_stats:
            first_half_stats[winner] = {"wins": 0, "second": 0, "third": 0}
        if second not in first_half_stats:
            first_half_stats[second] = {"wins": 0, "second": 0, "third": 0}
        if third not in first_half_stats:
            first_half_stats[third] = {"wins": 0, "second": 0, "third": 0}

        driver_stats[winner]["wins"] += 1
        driver_stats[second]["second"] += 1
        driver_stats[third]["third"] += 1

        first_half_stats[winner]["wins"] += 1
        first_half_stats[second]["second"] += 1
        first_half_stats[third]["third"] += 1


    for index, row in second_half.iterrows():
        winner = row["Winner"]
        second = row["Second Place Driver"]
        third = row["Third Place Driver"]

        if winner not in driver_stats:
            driver_stats[winner] = {"wins": 0, "second": 0, "third": 0}
        if second not in driver_stats:
            driver_stats[second] = {"wins": 0, "second": 0, "third": 0}
        if third not in driver_stats:
            driver_stats[third] = {"wins": 0, "second": 0, "third": 0}
            
        driver_stats[winner]["wins"] += 1
        driver_stats[second]["second"] += 1
        driver_stats[third]["third"] += 1   

    temp_champion_name = ""
    temp_champion_wins,temp_champion_second,temp_champion_third = 0, 0, 0

    for name, stats in driver_stats.items(): 
        if stats["wins"] > temp_champion_wins:
            temp_champion_wins = stats["wins"]
            temp_champion_second = stats["second"]
            temp_champion_third = stats["third"]
            temp_champion_name = name

        elif stats["wins"] == temp_champion_wins:
            if stats["second"] == temp_champion_second:
                if stats["third"] > temp_champion_third:
                    temp_champion_wins = stats["wins"]
                    temp_champion_second = stats["second"]
                    temp_champion_third = stats["third"]
                    temp_champion_name = name

            elif stats["second"] > temp_champion_second:
                temp_champion_wins = stats["wins"]
                temp_champion_second = stats["second"]
                temp_champion_third = stats["third"]
                temp_champion_name = name        
            
    champion_season[season] = {"name": temp_champion_name, "wins": temp_champion_wins}

    for name, stats in first_half_stats.items():
        all_rows.append({"season": season, "driver_name": name, "wins": stats["wins"], "second": stats["second"], "third": stats["third"], "is_champion": 1 if champion_season[season]["name"] == name else 0})

df_final = pd.DataFrame(all_rows)
x = df_final[["wins", "second", "third"]]
y = df_final["is_champion"]

model = LogisticRegression()
X_train, X_test, Y_train, Y_test = train_test_split(x,y, test_size= 0.2, random_state=42)
model.fit(X_train,Y_train)
prediction = model.predict(X_test)

print(prediction)
print(Y_test.values)
print(accuracy_score(Y_test, prediction))