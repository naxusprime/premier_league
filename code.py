import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("E0.csv")
#print(df) 

# selecting relevant column
#FTHG = full time home goals ,FTAG = fulll time away goals ,FTR = full time result
df_clean=df[['HomeTeam', 'AwayTeam', 'FTHG', 'FTAG', 'FTR']]
# print(df_clean.head())   it is to see first 5 rows of cleaned data set

# counting the results 
result_count=df_clean["FTR"].value_counts()
# to see no. of different outcomes print(result_count)

#caluclating percentage
total_games=len(df_clean)
home_win_pct =(result_count["H"]/total_games)*100
away_win_pct =(result_count["A"]/total_games)*100
draw_pct =(result_count["D"]/total_games)*100
print(f"Home win % is : {home_win_pct:.2f} %")
print(f"away win % is : {away_win_pct:.2f} %")

# group by hometeam to see goals at home 
home_goals= df_clean.groupby("HomeTeam")["FTHG"].sum()
# group by away team goals 
away_goals=df_clean.groupby("AwayTeam")["FTAG"].sum()
# combinig into total goals data frame
total_goals=home_goals + away_goals
total_goals = total_goals.sort_values(ascending=False)

# visualization part
plt.figure(figsize=(6,6))
labels=["Home Win","Away Win","Draw"]
sizes=(home_win_pct,away_win_pct,draw_pct)
colors=("#4211e3","#32a8a6","#ad4260")

plt.pie(sizes,labels=labels,colors=colors,autopct="%1.2f%%",startangle=140,explode=[0.1,0.1,0.1])
# Change the pad value to move the title higher (e.g., pad=30)
plt.title('Premier League Match Outcome Distribution', y=1.07)
plt.show()
 
 # visualization by total goals
plt.figure(figsize=(10,7))
plt.bar(total_goals.index, total_goals.values, color='salmon', edgecolor='black')
plt.title("TOTAL GOALS SCORED PER TEAM")
plt.xlabel("TEAM",labelpad=15)
plt.ylabel("GOAL SCORED",labelpad=10)
plt.xticks(rotation=45)
plt.grid(axis="y",linestyle="dotted",alpha=0.7,color="grey")
plt.tight_layout
plt.show()