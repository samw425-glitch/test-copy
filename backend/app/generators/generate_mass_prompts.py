
import os
import random

OUTPUT_DIR = os.path.expanduser("~/grandslam/backend/generated")
os.makedirs(OUTPUT_DIR, exist_ok=True)
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "mass_prompts.txt")


prom_keywords = [
    "Strapless prom dress", "Ball gown prom", "Mermaid prom dress", "Short prom dress",
    "Beaded prom dress", "Classic prom dress", "Formal prom dress", "Luxury prom dresses",
    "Prom dress trends 2025", "Prom dress ideas for teens", "Prom dress clearance",
    "Prom accessories", "Evening prom dress", "Prom shoes", "Off-shoulder prom dress"
]

bridal_keywords = [
    "Wedding gown", "Bridal dress", "Lace bridal gown", "A-line wedding dress",
    "Mermaid wedding gown", "Ball gown bridal dress", "Bridesmaid dress", "Wedding accessories",
    "Bridal bouquet", "Veil", "Bridal shoes", "Wedding jewelry", "Wedding hairstyle"
]

all_keywords = prom_keywords + bridal_keywords


styles = [
    "Write a captivating Instagram caption for",
    "Create a Facebook post promoting",
    "Generate a short blog intro about",
    "Compose a tweet highlighting",
    "Write a Pinterest post description for",
    "Create a TikTok video script for showcasing"
]


tones = [
    "in a fun and engaging tone",
    "in a luxurious and elegant tone",
    "in a modern and trendy tone",
    "with a playful and youthful vibe",
    "with a romantic and dreamy feel",
    "in a professional and polished style"
]

NUM_PROMPTS = 20000  

with open(OUTPUT_FILE, "w") as f:
    for _ in range(NUM_PROMPTS):
        keyword = random.choice(all_keywords)
        style = random.choice(styles)
        tone = random.choice(tones)
        f.write(f"{style} {keyword} {tone}.\n")

print(f"✅ 20,000 prompts generated and saved to {OUTPUT_FILE}")
