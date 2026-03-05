## /Striker-Tek-Elo-Rating-System/main.py

from fastapi import FastAPI

from Controllers.elo_controller import router as elo_router

app = FastAPI()

app.include_router(elo_router)
