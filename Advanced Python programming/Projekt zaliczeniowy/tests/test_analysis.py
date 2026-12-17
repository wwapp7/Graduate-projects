from core.match import Match
from core.dataset import MatchDataset
from analysis.teamstats import TeamStatsAnalysis
from analysis.trends import TeamTrendsAnalysis
from analysis.results import ResultsAnalysis


def test_teamstats_avg():
    m1 = Match("A", "B", 2, 1, stats={"Gole": (2, 1)})
    m2 = Match("A", "C", 1, 0, stats={"Gole": (1, 0)})

    dataset = MatchDataset([m1, m2])
    analysis = TeamStatsAnalysis(dataset)

    assert analysis.avg_stat_for_team("A", "Gole") == 1.5


def test_trends_points():
    m1 = Match("A", "B", 1, 0)  # 3
    m2 = Match("A", "C", 1, 1)  # 1
    m3 = Match("D", "A", 2, 0)  # 0

    dataset = MatchDataset([m1, m2, m3])
    analysis = TeamTrendsAnalysis(dataset)

    assert analysis.points_trend("A") == [3, 4, 4]

def test_results_league():
    m1 = Match("A", "B", 2, 0)
    m2 = Match("C", "D", 1, 1)
    m3 = Match("E", "F", 0, 3)

    dataset = MatchDataset([m1, m2, m3])
    analysis = ResultsAnalysis(dataset)

    res = analysis.league_results()

    assert res["H"] == 1
    assert res["D"] == 1
    assert res["A"] == 1


def test_teamstats_avg_ignores_missing_stat():
    m1 = Match("A", "B", 2, 1, stats={"Gole": (2, 1)})
    m2 = Match("A", "C", 1, 0)

    analysis = TeamStatsAnalysis(MatchDataset([m1, m2]))

    assert analysis.avg_stat_for_team("A", "Gole") == 2
