class TennisGame:
    SCORE_NAMES = {
        0: "Love",
        1: "Fifteen",
        2: "Thirty",
        3: "Forty",
    }
    DEUCE_THRESHOLD = 3
    ENDGAME_THRESHOLD = 4
    ADVANTAGE_DIFFERENCE = 1

    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.player1_score += 1
        elif player_name == self.player2_name:
            self.player2_score += 1

    def get_score(self):
        if self._is_tied():
            return self._tied_score()
        if self._is_endgame():
            return self._endgame_score()
        return self._regular_score()

    def _is_tied(self):
        return self.player1_score == self.player2_score

    def _is_endgame(self):
        return (
            self.player1_score >= self.ENDGAME_THRESHOLD
            or self.player2_score >= self.ENDGAME_THRESHOLD
        )

    def _tied_score(self):
        if self.player1_score >= self.DEUCE_THRESHOLD:
            return "Deuce"
        return f"{self.SCORE_NAMES[self.player1_score]}-All"

    def _endgame_score(self):
        score_difference = abs(self.player1_score - self.player2_score)
        leader = self._leading_player()

        if score_difference == self.ADVANTAGE_DIFFERENCE:
            return f"Advantage {leader}"
        return f"Win for {leader}"

    def _leading_player(self):
        if self.player1_score > self.player2_score:
            return self.player1_name
        return self.player2_name

    def _regular_score(self):
        player1_term = self.SCORE_NAMES[self.player1_score]
        player2_term = self.SCORE_NAMES[self.player2_score]
        return f"{player1_term}-{player2_term}"
