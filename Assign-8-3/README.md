# 2024-25 NHL Regular-Season Standings

This Python application downloads one public
[Wikipedia season article](https://en.wikipedia.org/wiki/2024%E2%80%9325_NHL_season)
and uses BeautifulSoup to extract the final regular-season standings for all
32 NHL teams. Wikipedia permits programmatic access subject to its
[robot policy](https://wikitech.wikimedia.org/wiki/Robot_policy).

From this folder, install the dependencies and run the application:

```powershell
python -m pip install -r requirements.txt
python nhl_standings.py
```

The script builds a Pandas DataFrame with the team name, games played, wins,
losses, overtime losses, goals for, goals against, and standings points.
It calculates each team's goal differential (goals for minus goals against),
then prints the standings sorted by points, the average points per team, and
the team with the best goal differential. Each successful run refreshes
`nhl_standings.csv` beside the script.
