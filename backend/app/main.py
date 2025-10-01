from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import openai
import os


load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

app = FastAPI()

@app.get("/api/prompts")
def get_prompts():
    return [
        "wedding dress — Step into elegance — Bridal Palace Bellevue has you covered!",
        "wedding dress — Your perfect dress awaits at Bridal Palace Bellevue!",
        "bridal gown — Discover your dream dress today at Bridal Palace Bellevue!"
    ]

class PromptRequest(BaseModel):
    prompt: str

@app.post("/api/generate")
def generate_prompt(request: PromptRequest):
    if not openai.api_key:
        raise HTTPException(status_code=500, detail="OpenAI API key not set")

    try:
        response = openai.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a marketing prompt generator."},
                {"role": "user", "content": f"Generate a short marketing prompt for: {request.prompt}"}
            ],
            temperature=0.7,
            max_tokens=900
        )
        text = response.choices[0].message.content.strip()
        return {"generated": text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
