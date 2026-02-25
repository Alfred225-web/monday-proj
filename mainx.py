from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from dotenv import load_dotenv
import os

load_dotenv()

from monday_service import fetch_board_items
from data_parser import monday_to_dataframe
from cleaning import clean_dataframe
from analytics import *
from ai_parser import extract_intent

app = FastAPI()

# Setup templates folder
templates = Jinja2Templates(directory="templates")

# Home page route (UI)
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# Chat endpoint
@app.post("/chat")
def chat(question: str):

    intent = extract_intent(question)

    deals_json = fetch_board_items(os.getenv("DEALS_BOARD_ID"))
    work_json = fetch_board_items(os.getenv("WORK_BOARD_ID"))

    deals_df = clean_dataframe(monday_to_dataframe(deals_json))
    work_df = clean_dataframe(monday_to_dataframe(work_json))

    if intent == "total_revenue":
        result = total_closed_revenue(deals_df)
        return {"insight": f"Total Closed Revenue: ₹{result:,.2f}"}

    elif intent == "pipeline_health":
        total = pipeline_value(deals_df)
        return {"insight": f"Current Pipeline Value: ₹{total:,.2f}"}

    elif intent == "revenue_by_sector":
        sector_data = revenue_by_sector(deals_df)
        return {"insight": sector_data.to_dict()}

    elif intent == "delayed_projects":
        delayed = delayed_projects(work_df)
        return {"insight": f"Delayed Projects: {len(delayed)}"}

    return {"insight": "Could you clarify your question?"}