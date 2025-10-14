import pandas as pd
import numpy as np

df=pd.read_csv("../../DATASETS/ipl-matches.csv")

def TeamApi():

      teams=list(set(list(df['Team1'])+list(df['Team2'])))
      team_dict={
            'teams':teams
      }
      return team_dict


def Team_vs_team(team1,team2):
      temdf=df[((df['Team1']==team1) &( df['Team2']==team2)) | ((df['Team1']==team2) &( df['Team2']==team1))]
      total_matches=temdf.shape[0]
      matches_won_byteam1=temdf['WinningTeam'].value_counts()[team1]
      matches_won_byteam2=temdf['WinningTeam'].value_counts()[team2]
      draws=total_matches-(matches_won_byteam1+matches_won_byteam2)

      response={
            'Total':total_matches,
            f'{team1} Wons':int(matches_won_byteam1),
            f'{team2} Wons':int(matches_won_byteam2),
            'Draws':int(draws)

      }
      return response

print(Team_vs_team('Rajasthan Royals','Royal Challengers Bangalore'))