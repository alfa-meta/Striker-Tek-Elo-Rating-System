## /Striker-Tek-Elo-Rating-System/elo_requests.py

from pydantic import BaseModel


class EloUpdateRequest(BaseModel):
    player_a_name: str
    player_a_score: float
    player_b_name: str
    player_b_score: float

class EloUpdateResponse(BaseModel):
    player_a_name: str
    player_a_score: float
    player_a_score_on_win: float
    player_a_score_on_loss: float
    player_a_score_gain_on_win: str
    player_a_score_loss_on_lose: str

    player_b_name: str
    player_b_score: float
    player_b_score_on_win: float
    player_b_score_on_loss: float
    player_b_score_gain_on_win: str
    player_b_score_loss_on_lose: str
