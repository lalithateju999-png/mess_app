from datetime import datetime, timedelta, timezone
from typing import Literal

from fastapi import FastAPI, Request
from pydantic import BaseModel, Field
from workers import asgi

from menu import WEEK

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)


# The shape a rating must have
class Rating(BaseModel):
    meal: Literal["breakfast", "lunch", "dinner"]
    stars: int = Field(ge=1, le=5, strict=True)
    browser_id: str = Field(min_length=36, max_length=36)


@app.get("/menu")
def read_menu():
    india = timezone(timedelta(hours=5, minutes=30))
    today = datetime.now(india).strftime("%A")
    return WEEK[today]


@app.post("/rate")
async def rate_meal(rating: Rating, request: Request):
    db = request.scope["env"].DB
    # date() gives UTC time, so add 5 hours 30 minutes to get India's date
    await db.prepare(
        "INSERT INTO ratings (day, meal, stars, browser_id) "
        "VALUES (date('now', '+5 hours', '+30 minutes'), ?, ?, ?) "
        "ON CONFLICT (day, meal, browser_id) DO UPDATE SET stars = excluded.stars"
    ).bind(rating.meal, rating.stars, rating.browser_id).run()
    return {"saved": rating}


@app.get("/average")
async def read_average(request: Request):
    db = request.scope["env"].DB
    result = await db.prepare(
        "SELECT meal, ROUND(AVG(stars), 1) AS average "
        "FROM ratings "
        "WHERE day = date('now', '+5 hours', '+30 minutes') "
        "GROUP BY meal"
    ).run()
    return result["results"]



Default = asgi.entrypoint(app)