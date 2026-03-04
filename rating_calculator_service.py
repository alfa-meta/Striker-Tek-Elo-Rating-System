## /Striker-Tek-Elo-Rating-System/rating_calculator_service.py

from typing import Tuple
from elo_requests import EloUpdateResponse, EloUpdateRequest


class RatingCalculatorService:
    def __init__(self, k_factor, scaling_constant):
        self.__k_factor: int = k_factor
        self.__scaling_constant: int = scaling_constant

    def get_k_factor(self) -> int:
        return self.__k_factor

    def elo_expected_score_probability(
        self,
        player_a_score: float,
        player_b_score: float
    ) -> Tuple[float, float]:
        expected_score_player_a: float = 1 / (1 + 10**((player_b_score - player_a_score) / self.__scaling_constant))
        expected_score_player_b: float = 1 - expected_score_player_a  # Fixed: was using player_a_score
        return (expected_score_player_a, expected_score_player_b)

    def elo_updated_score(
        self,
        request: EloUpdateRequest,
    ) -> EloUpdateResponse:
        expected_probability: Tuple[float, float] = self.elo_expected_score_probability(
            request.player_a_score,
            request.player_b_score
        )

        player_a_score_change_on_win: float = self.__k_factor * (1 - expected_probability[0])
        player_a_score_change_on_lose: float = self.__k_factor - player_a_score_change_on_win
        player_b_score_change_on_win: float = self.__k_factor * (1 - expected_probability[1])
        player_b_score_change_on_lose: float = self.__k_factor - player_b_score_change_on_win

        player_a_score_on_win = request.player_a_score + player_a_score_change_on_win
        player_a_score_on_loss = request.player_a_score - player_a_score_change_on_lose
        player_b_score_on_win = request.player_b_score + player_b_score_change_on_win
        player_b_score_on_loss = request.player_b_score - player_b_score_change_on_lose

        elo_update_response: EloUpdateResponse = EloUpdateResponse(
            player_a_name=request.player_a_name,
            player_a_score=request.player_a_score,
            player_a_score_on_loss=player_a_score_on_loss,
            player_a_score_on_win=player_a_score_on_win,
            player_a_score_gain_on_win="+" + str(player_a_score_change_on_win),    
            player_a_score_loss_on_lose="-" + str(player_a_score_change_on_lose),
            player_b_name=request.player_b_name,
            player_b_score=request.player_b_score,
            player_b_score_on_loss=player_b_score_on_loss,
            player_b_score_on_win=player_b_score_on_win,
            player_b_score_gain_on_win="+" + str(player_b_score_change_on_win),   
            player_b_score_loss_on_lose="-" + str(player_b_score_change_on_lose),
        )

        return elo_update_response  