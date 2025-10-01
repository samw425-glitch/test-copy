import random
import json
import os

OUTPUT_FILE = os.path.expanduser("~/grandslam/backend/results/bridal_prom_prompts.json")

prom_keywords = [
    "Strapless prom dress", "Ball gown prom", "Mermaid prom dress", "A-line prom dress",
    "Short prom dress", "Chiffon prom dress", "Off-shoulder prom dress", "Beaded prom dress",
    "Luxury prom dresses", "Prom accessories", "Prom fashion inspiration", "Prom hairstyles",
    "Prom shoes", "Prom makeup tips", "Prom dress clearance", "Designer prom dress",
    "Prom night outfit ideas", "Prom dress patterns", "Prom dress colors 2025",
    "Affordable prom dresses", "Glamorous prom look", "Formal prom dress"
]

bridal_keywords = [
    "Wedding dress", "Bridal gown", "Lace wedding dress", "Mermaid bridal gown",
    "A-line wedding dress", "Ball gown bridal", "Vintage wedding dress", "Bridesmaid dress",
    "Elegant bridal gown", "Luxury wedding dress", "Beach wedding dress", "Couture bridal",
    "Bridal accessories", "Bridal veil", "Bridal shoes", "Wedding dress shopping tips",
    "Designer bridal gown", "Classic wedding dress", "Modern bridal gown", "Bridal fashion inspiration"
]

cta_templates = [
    "Step into elegance — find your dream {type} at Bridal Palace Bellevue!",
    "Make your {type} unforgettable — shop the latest styles now!",
    "Turn heads at {type} — explore our exclusive collection today!",
    "Discover your perfect fit — Bridal Palace Bellevue has you covered!",
    "Be the belle of the ball — start your {type} look here!",
    "Glamorous, chic, unforgettable — get your {type} now!",
    "From classic to trendy — shop {type} that wow!",
    "Sparkle all night — choose your {type} at Bridal Palace Bellevue!",
    "Your perfect {type} starts here — explore our latest arrivals!",
    "Look stunning, feel confident — get your {type} today!"
]

NUM_PROMPTS = 2500

def generate_prompts(keywords, type_name):
    prompts = []
    for _ in range(NUM_PROMPTS):
        keyword = random.choice(keywords)
        cta = random.choice(cta_templates).format(type=type_name)
        prompts.append(f"{keyword} — {cta}")
    return prompts

all_prompts = generate_prompts(prom_keywords, "prom dress") + generate_prompts(bridal_keywords, "wedding dress")

os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

with open(OUTPUT_FILE, "w") as f:
    json.dump(all_prompts, f, indent=2)

print(f"✅ Generated {len(all_prompts)} prompts saved to {OUTPUT_FILE}")
