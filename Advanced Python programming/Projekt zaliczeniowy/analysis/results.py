from core.analysis_base import AnalysisBase

class ResultsAnalysis(AnalysisBase):

    def league_results(self) -> dict:
        res = {"H": 0, "D": 0, "A": 0}
        for m in self.dataset.matches:
            res[m.result()] += 1
        return res

    def run(self):
        return True
