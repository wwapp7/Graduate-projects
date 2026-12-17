from data.loader import DataLoader
from analysis.results import ResultsAnalysis

def main():
    loader = DataLoader()
    _, dataset = loader.load("2425", "Anglia")
    analysis = ResultsAnalysis(dataset)
    print(analysis.league_results())

if __name__ == "__main__":
    main()
