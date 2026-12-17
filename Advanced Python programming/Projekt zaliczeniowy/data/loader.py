import pandas as pd
from data.constants import country_codes, stats
from utils.time_decorator import time_decorator
from core.match import Match
from core.dataset import MatchDataset

class DataLoader:

    @staticmethod
    def _odds(row, col: str) -> float | None:
        try:
            value = float(row.get(col))
        except (TypeError, ValueError):
            return None
        return None if pd.isna(value) else value

    @time_decorator
    def load(self, season: str, country: str) -> MatchDataset:
        code = country_codes[country]
        url = f"https://www.football-data.co.uk/mmz4281/{season}/{code}.csv"
        df = pd.read_csv(url).dropna(subset=["HomeTeam", "AwayTeam", "FTHG", "FTAG"])

        matches = []

        for _, r in df.iterrows():
            match_stats = {
                name: (int(r[h]), int(r[a]))
                for name, (h, a) in stats.items()
                if h in df.columns and a in df.columns
                and pd.notna(r[h]) and pd.notna(r[a])
            }

            matches.append(
                Match(
                    home_team=r["HomeTeam"],
                    away_team=r["AwayTeam"],
                    fthg=int(r["FTHG"]),
                    ftag=int(r["FTAG"]),
                    odds_h=self._odds(r, "B365H"),
                    odds_d=self._odds(r, "B365D"),
                    odds_a=self._odds(r, "B365A"),
                    stats=match_stats
                )
            )

        return MatchDataset(matches)
