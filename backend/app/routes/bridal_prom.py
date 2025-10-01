from fastapi import APIRouter
from typing import List

router = APIRouter()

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

store_name = "Bridal Palace Bellevue"

def generate_prompts(keywords: List[str]):
    prompts = []
    for kw in keywords:
        prompts.append(f"{kw} — Step into elegance — {store_name} has you covered!")
        prompts.append(f"{kw} — Your perfect dress awaits at {store_name}!")
        prompts.append(f"{kw} — Discover your dream dress today at {store_name}!")
    return prompts

@router.get("/prompts", response_model=List[str])
def get_all_prompts():
    all_keywords = bridal_keywords + prom_keywords
    return generate_prompts(all_keywords)
