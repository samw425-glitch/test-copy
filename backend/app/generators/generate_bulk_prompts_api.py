import itertools
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import json
from io import StringIO

app = FastAPI(title="Bridal & Prom Bulk Prompt Generator")

bridal_keywords = [
    "wedding dress", "bridal gown", "bridal accessories",
    "veil ideas", "bridal hairstyle", "bridal bouquet",
    "bridal shoes", "bridal makeup tips"
]

prom_keywords = [
    "strapless prom dress", "ball gown prom", "prom dress trends 2025",
    "prom accessories", "evening prom dress", "mermaid prom dress",
    "prom shoes", "prom hairstyles"
]

adjectives = ["elegant", "stunning", "luxurious", "classic", "modern"]
calls_to_action = [
    "Step into elegance", 
    "Your perfect dress awaits", 
    "Discover your dream dress", 
    "Turn heads at prom", 
    "Make your day unforgettable"
]

store_name = "Bridal Palace Bellevue"

all_keywords = bridal_keywords + prom_keywords

def generate_prompt(kw, adj, cta):
    return f"{kw} — {adj} — {cta} — {store_name}"

def prompt_generator(n=20000, chunk_size=1000):
    combo_cycle = itertools.cycle(itertools.product(all_keywords, adjectives, calls_to_action))
    count = 0
    buffer = []
    
    while count < n:
        kw, adj, cta = next(combo_cycle)
        buffer.append(generate_prompt(kw, adj, cta))
        count += 1
        
        if len(buffer) >= chunk_size or count == n:
            chunk = json.dumps(buffer)
            yield chunk + "\n"
            buffer = []

@app.get("/bulk_prompts")
def get_bulk_prompts():
    return StreamingResponse(prompt_generator(), media_type="application/json")
