## /Striker-Tek-Elo-Rating-System/elo_controller.py

from fastapi import APIRouter

from DTOs.Requests.elo_requests import EloUpdateRequest, EloUpdateResponse
from Services.rating_calculator_service import RatingCalculatorService

router = APIRouter()

rating_service = RatingCalculatorService(k_factor=32, scaling_constant=400)


@router.post("/elo/update", response_model=EloUpdateResponse)
def update_elo(request: EloUpdateRequest) -> EloUpdateResponse:

    elo_update_response: EloUpdateResponse = rating_service.elo_updated_score(
        request
    )

    return elo_update_response