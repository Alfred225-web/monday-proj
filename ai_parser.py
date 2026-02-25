from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env")

client = Groq(api_key=api_key)

def extract_intent(question: str):
    prompt = f"""
    Classify the business question into ONE of these categories:
    total_revenue
    pipeline_health
    revenue_by_sector
    delayed_projects

    Only return the category name.
    Question: {question}
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip().split("\n")[0]