from core.match import Match

class MatchDataset:
    def __init__(self, matches: list[Match]):
        self.matches = matches

    def teams(self) -> list[str]:
        teams = set()
        for m in self.matches:
            teams.add(m.home_team)
            teams.add(m.away_team)
        return sorted(teams)
