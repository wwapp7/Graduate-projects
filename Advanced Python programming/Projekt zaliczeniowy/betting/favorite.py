from betting.strategy_base import BettingStrategy

class FavoriteStrategy(BettingStrategy):

    def pick(self, match):
        if not match.has_odds():
            return None

        odds = {"H": match.odds_h, "D": match.odds_d, "A": match.odds_a}
        return min(odds, key=odds.get)
