# StrikerTek Elo Rating System

A lightweight REST API for calculating Elo rating changes between two players. Built with FastAPI.

---

## Overview

Given two players' current Elo scores, the service computes what each player's score would become after a win or a loss — without requiring the match result upfront. This makes it useful for pre-match previews as well as post-match updates.

---

## Project Structure

```
Striker-Tek-Elo-Rating-System/
├── main.py                      # FastAPI app entry point
├── elo_controller.py            # Route definitions
├── rating_calculator_service.py # Elo calculation logic
└── elo_requests.py              # Pydantic request/response models
```

---

## API

### `POST /elo/update`

Calculates projected Elo scores for both players across all possible outcomes.

**Request body:**

```json
{
  "player_a_name": "Alice",
  "player_a_score": 1200.0,
  "player_b_name": "Bob",
  "player_b_score": 1100.0
}
```

**Response:**

```json
{
  "player_a_name": "Alice",
  "player_a_score": 1200.0,
  "player_a_score_on_win": 1214.55,
  "player_a_score_on_loss": 1182.55,
  "player_a_score_gain_on_win": "+14.55",
  "player_a_score_loss_on_lose": "-17.45",
  "player_b_name": "Bob",
  "player_b_score": 1100.0,
  "player_b_score_on_win": 1117.45,
  "player_b_score_on_loss": 1082.55,
  "player_b_score_gain_on_win": "+17.45",
  "player_b_score_loss_on_lose": "-14.55"
}
```

---

## Elo Configuration

The service is initialised in `elo_controller.py` with the following defaults:

| Parameter          | Value | Description                                         |
|--------------------|-------|-----------------------------------------------------|
| `k_factor`         | 32    | Maximum rating change per match                     |
| `scaling_constant` | 400   | Controls sensitivity of win probability to score gap |

These are standard chess Elo values. Adjust them in `elo_controller.py` if needed.

---

## How It Works

**Expected score probability:**

$$E_A = \frac{1}{1 + 10^{(R_B - R_A) / 400}}$$

**Score change:**

$$\Delta_{win} = K \times (1 - E_A)$$
$$\Delta_{loss} = K - \Delta_{win}$$

A higher-rated player gains fewer points for a win and loses more for a loss, reflecting the lower upset probability.

---

## Running Locally

**Requirements:** Python 3.8+

```bash
pip install fastapi uvicorn pydantic
```

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`.

Interactive docs (Swagger UI) are served automatically at `http://localhost:8000/docs`.

---

## Dependencies

| Package    | Purpose              |
|------------|----------------------|
| `fastapi`  | Web framework        |
| `uvicorn`  | ASGI server          |
| `pydantic` | Request/response validation |