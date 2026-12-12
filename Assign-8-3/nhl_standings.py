"""Collect and analyze team standings for the 2024-25 NHL regular season."""

import sys
from pathlib import Path
from urllib.request import Request, urlopen

import pandas as pd
from bs4 import BeautifulSoup

SOURCE_URL = "https://en.wikipedia.org/wiki/2024%E2%80%9325_NHL_season"
OUTPUT_FILE = Path(__file__).resolve().with_name("nhl_standings.csv")
STAT_COLUMNS = {
    "GP": "games_played",
    "W": "wins",
    "L": "losses",
    "OTL": "overtime_losses",
    "GF": "goals_for",
    "GA": "goals_against",
    "Pts": "points",
}


def collect_standings():
    """Download the season article and extract its regular-season standings."""
    request = Request(SOURCE_URL, headers={"User-Agent": "CMPS360-NHLStandings/1.0"})
    with urlopen(request, timeout=20) as response:
        soup = BeautifulSoup(response.read(), "html.parser")

    records = []
    for table in soup.select("table"):
        rows = table.find_all("tr")
        for index, row in enumerate(rows):
            header_cells = row.find_all("th", recursive=False)
            headers = [cell.get_text(strip=True).removesuffix("vte") for cell in header_cells]
            if not {"Team", *STAT_COLUMNS}.issubset(headers):
                continue

            # Team names are linked. The surrounding text may include playoff markers.
            for team_row in rows[index + 1:]:
                cells = team_row.find_all(["th", "td"], recursive=False)
                if len(cells) != len(headers) or not team_row.get_text(strip=True):
                    continue
                values = dict(zip(headers, cells))
                team_link = values["Team"].find("a")
                if team_link is None:
                    raise ValueError("A standings row is missing its team name.")

                record = {"team": team_link.get_text(" ", strip=True)}
                for header, name in STAT_COLUMNS.items():
                    record[name] = int(values[header].get_text(strip=True))
                records.append(record)

    standings = pd.DataFrame(records)
    if len(standings) != 32 or standings["team"].nunique() != 32:
        raise ValueError("Expected standings for all 32 teams exactly once.")

    standings["goal_differential"] = standings["goals_for"] - standings["goals_against"]
    return standings.sort_values("points", ascending=False, kind="stable")


def main():
    try:
        standings = collect_standings()
        standings.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")
    except (OSError, ValueError) as error:
        print(f"Could not collect or export NHL standings: {error}", file=sys.stderr)
        return 1

    print("2024-25 NHL regular-season standings, sorted by points")
    print(standings.to_string(index=False))
    print(f"\nTeams collected: {len(standings)}")
    print(f"Average points per team: {standings['points'].mean():.2f}")

    leader = standings.loc[standings["goal_differential"].idxmax()]
    print(f"Best goal differential: {leader['team']} ({leader['goal_differential']:+d})")
    print(f"CSV saved to {OUTPUT_FILE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
