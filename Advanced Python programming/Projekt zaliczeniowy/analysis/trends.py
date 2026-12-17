from core.analysis_base import AnalysisBase

class TeamTrendsAnalysis(AnalysisBase):

    def points_trend(self, team: str) -> list[int]:
        cumulative = []
        total = 0

        for m in self.dataset.matches:
            pts = m.points_for(team)
            if pts is not None:
                total += pts
                cumulative.append(total)

        return cumulative

    def run(self):
        return True
