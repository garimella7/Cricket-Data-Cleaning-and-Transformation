
import pandas as pd
import json

# MATCH RESULTS JSON PROCESSING

with open(r"C:\RAVI\Data Analytics Training\POWER BI PROJECTS\Cricket_Data_Analysis\data-analytics-project-for-beginners\t20_json_files\t20_wc_match_results.json") as f:
    data = json.load(f)
    
data

df = pd.DataFrame(data[0]['matchSummary'])
df.head()
df.shape

df.rename({"scorecard" : "match_id"}, axis = 1, inplace = True)

# CREATE MATCH ID'S DICTIONARY

match_ids = {}

for index, row in df.iterrows():
    key1 = row["team1"] + " Vs " + row["team2"]
    key2 = row["team2"] + " Vs " + row["team1"]
    match_ids[key1] = row["match_id"]
    match_ids[key2] = row["match_id"]

match_ids

df.to_csv(r'C:\RAVI\Data Analytics Training\POWER BI PROJECTS\Cricket_Data_Analysis/dim_match_summary.csv', index = False)



# BATTING SUMMARY JSON PROCESSING

with open(r"C:\RAVI\Data Analytics Training\POWER BI PROJECTS\Cricket_Data_Analysis\data-analytics-project-for-beginners\t20_json_files\t20_wc_batting_summary.json") as f:
    data2 = json.load(f)
    
data2

all_records = []

for rec in data2:
    all_records.extend(rec["battingSummary"])

df2 = pd.DataFrame(all_records)
df2.head()

df2["Out/Not Out"] = df2.dismissal.apply(lambda x: "Out" if len(x) > 0 else "Not Out")

df2.drop(columns=["dismissal"], inplace=True)

# Cleaning Special Characters
df2['batsmanName'] = df2['batsmanName'].apply(lambda x: x.replace('â€', ''))
df2['batsmanName'] = df2['batsmanName'].apply(lambda x: x.replace('\xa0', ''))


# CREATE A MATCH ID COLUMN IN DF2

df2["match_id"] = df2.match.map(match_ids)

df2.to_csv(r'C:\RAVI\Data Analytics Training\POWER BI PROJECTS\Cricket_Data_Analysis/fact_bating_summary.csv', index = False)



# BOWLING SUMMARY JSON PROCESSING

with open(r"C:\RAVI\Data Analytics Training\POWER BI PROJECTS\Cricket_Data_Analysis\data-analytics-project-for-beginners\t20_json_files\t20_wc_bowling_summary.json") as f:
    data3 = json.load(f)
    
data3

all_bowling_records = []

for rec in data3:
    all_bowling_records.extend(rec["bowlingSummary"])

df3 = pd.DataFrame(all_bowling_records)
df3.head()

df3["match_id"] = df3.match.map(match_ids)

df3.to_csv('C:\RAVI\Data Analytics Training\POWER BI PROJECTS\Cricket_Data_Analysis/fact_bowling_summary.csv', index = False)


# PLAYERS INFO JSON PROCESSING

with open(r"C:\RAVI\Data Analytics Training\POWER BI PROJECTS\Cricket_Data_Analysis\data-analytics-project-for-beginners\t20_json_files\t20_wc_player_info.json") as f:
    data4 = json.load(f)

data4
df4 = pd.DataFrame(data4)
df4.head()

df4['name'] = df4['name'].apply(lambda x: x.replace('â€', ''))
df4['name'] = df4['name'].apply(lambda x: x.replace('†', ''))
df4['name'] = df4['name'].apply(lambda x: x.replace('\xa0', ''))


df4.to_csv(r'C:\RAVI\Data Analytics Training\POWER BI PROJECTS\Cricket_Data_Analysis/dim_players_no_images.csv', index = False)



















