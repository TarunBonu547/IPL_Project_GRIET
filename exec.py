import pandas as pd

players = pd.read_csv("IPL_Project/data/ipl_players.csv")
innings = pd.read_csv("IPL_Project/data/ipl_innings.csv")

assert players['player_id'].is_unique, "player_id is not unique in players"
assert (innings['runs'] >= 0).all(), "Negative runs detected in innings data"

merged = pd.merge(players,innings,on="player_id",how="left",validate="many_to_one",indicator=True)
assert len(merged) == len(innings),"Some data is missing"
assert (merged['_merge'] == 'both').all(),"Some player records are missing"

total_runs = merged.groupby(["team",'player_id','player_name'],as_index=False).agg(runs=("runs","sum"))
assert total_runs['runs'].sum() == innings['runs'].sum(), "Total runs do not match original total"

highest = total_runs.sort_values(['team',"runs","player_id"],ascending=[True,True,False]).drop_duplicates(subset=["team"],keep="last")
assert len(highest) == players['team'].nunique(),"Expected one highest scorer per team"
print(highest)