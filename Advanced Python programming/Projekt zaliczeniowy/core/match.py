class Match:
    def __init__(
        self,
        home_team: str,
        away_team: str,
        fthg: int,
        ftag: int,
        odds_h: float | None = None,
        odds_d: float | None = None,
        odds_a: float | None = None,
        stats: dict | None = None
    ):
        self.home_team = home_team
        self.away_team = away_team
        self.fthg = fthg
        self.ftag = ftag
        self.odds_h = odds_h
        self.odds_d = odds_d
        self.odds_a = odds_a
        self.stats = stats or {}

    def result(self) -> str:
        if self.fthg > self.ftag:
            return "H"
        if self.fthg < self.ftag:
            return "A"
        return "D"

    def odds(self, outcome: str) -> float | None:
        return {"H": self.odds_h, "D": self.odds_d, "A": self.odds_a}[outcome]

    def has_odds(self) -> bool:
        return None not in (self.odds_h, self.odds_d, self.odds_a)

    def points_for(self, team: str) -> int | None:
        if team not in (self.home_team, self.away_team):
            return None

        if self.result() == "D":
            return 1

        if self.result() == "H" and team == self.home_team:
            return 3
        if self.result() == "A" and team == self.away_team:
            return 3

        return 0

    def stat_for(self, team: str, stat_name: str) -> int:
        if stat_name not in self.stats:
            return 0

        home_val, away_val = self.stats[stat_name]
        return home_val if team == self.home_team else away_val
