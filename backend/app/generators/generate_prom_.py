import os
from datetime import datetime

KEYWORDS = [
    "prom dresses Bellevue",
    "luxury prom gowns",
    "Bellevue prom fashion",
    "modern prom dress trends",
    "prom dress shopping Bellevue",
    "elegant prom dresses",
    "prom accessories Bellevue",
    "short prom dresses",
    "long prom gowns",
    "plus-size prom dresses Bellevue",
    "unique prom styles",
    "prom party outfits Bellevue",
    "sparkly prom gowns",
    "prom dress inspiration",
    "prom season 2025 Bellevue",
]

CTAS = [
    "Book your prom dress appointment today!",
    "Find your perfect prom look at Bridal Palace Bellevue.",
    "Step into style and shine at your prom night.",
    "Discover Bellevue’s top prom dress collection now.",
    "Make your prom unforgettable with the perfect gown."
]

def generate_content(keywords, ctas):
    prompts = []
    for kw in keywords:
        for cta in ctas:
            prompts.append(
                f"Create a modern, engaging social media post for Bridal Palace Bellevue. "
                f"Focus on the keyword: '{kw}'. End with this CTA: '{cta}'"
            )
    return prompts

if __name__ == "__main__":
    output_dir = "prom_content"
    os.makedirs(output_dir, exist_ok=True)

    prompts = generate_content(KEYWORDS, CTAS)

    filename = os.path.join(output_dir, f"prom_prompts_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n\n".join(prompts))

    print(f"✅ Generated {len(prompts)} prompts.")
    print(f"Saved to: {filename}")
