from betting.strategy_base import BettingStrategy

class HighOddsStrategy(BettingStrategy):

    def __init__(self, threshold: float = 5.0, stake: float = 1.0):
        super().__init__(stake)
        self.threshold = threshold

    def pick(self, match):
        for outcome in ("H", "D", "A"):
            odd = match.odds(outcome)
            if odd is not None and odd > self.threshold:
                return outcome
        return None
