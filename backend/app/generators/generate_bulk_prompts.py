import itertools
import json
from pathlib import Path

bridal_keywords = [
    "wedding dresses", "bridal gowns", "bridal accessories",
    "veils", "bridesmaids", "formal wear",
    "bridal fitting", "bridal alterations"
]

prom_keywords = [
    "strapless prom dress", "ball gown prom", "prom dress trends 2025",
    "prom accessories", "evening prom dress", "homecoming dresses",
    "Sherri Hill", "pagent dresses"
]

adjectives = ["amazing", "stunning", "luxurious", "classic", "modern"]
calls_to_action = [
    "visit our store today", 
    "Make a appointment, Your dress awaits", 
    "Discover Bridal your dream dress", 
    "Turn heads at prom", 
    "Make your day unforgettable"
]

store_name = "Bridal Palace Bellevue"

output_dir = Path(__file__).parent / "generated"
output_dir.mkdir(exist_ok=True)

def generate_prompt(kw, adj, cta):
    return f"{kw} — {adj} — {cta} — {store_name}"

def generate_bulk_prompts(n=30000):
    all_keywords = bridal_keywords + prom_keywords
    prompts = []

    for i, (kw, adj, cta) in enumerate(itertools.cycle(itertools.product(all_keywords, adjectives, calls_to_action))):
        prompts.append(generate_prompt(kw, adj, cta))
        if len(prompts) >= n:
            break

    output_file = output_dir / "bulk_prompts.json"
    with open(output_file, "w") as f:
        json.dump(prompts, f, indent=2)
    print(f"{len(prompts)} prompts generated at {output_file}")

if __name__ == "__main__":
    generate_bulk_prompts()
