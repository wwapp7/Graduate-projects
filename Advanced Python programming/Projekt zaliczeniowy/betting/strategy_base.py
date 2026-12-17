from abc import ABC, abstractmethod

class BettingStrategy(ABC):

    def __init__(self, stake: float = 1.0):
        self.stake = stake
        self.bets_placed = 0
        self.total_profit = 0.0

    @abstractmethod
    def pick(self, match) -> str | None:
        pass

    def bet_result(self, match) -> float | None:
        pick = self.pick(match)
        if pick is None:
            return None

        if pick == match.result():
            return match.odds(pick) * self.stake - self.stake
        return -self.stake

    def simulate(self, dataset):
        profit = 0
        history = []
        self.bets_placed = 0

        for m in dataset.matches:
            result = self.bet_result(m)
            if result is not None:
                profit += result
                self.bets_placed += 1

            history.append(profit)

        self.total_profit = profit
        return history

    def roi(self) -> float:
        if self.bets_placed == 0:
            return 0.0
        return 100 * self.total_profit / (self.bets_placed * self.stake)
