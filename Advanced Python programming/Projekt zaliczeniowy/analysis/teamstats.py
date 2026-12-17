from core.analysis_base import AnalysisBase

class TeamStatsAnalysis(AnalysisBase):

    def avg_stat_for_team(self, team: str, stat_name: str) -> float:
        values = [
            m.stat_for(team, stat_name)
            for m in self.dataset.matches
            if team in (m.home_team, m.away_team) and stat_name in m.stats
        ]
        return sum(values) / len(values) if values else 0

    def run(self):
        return True
