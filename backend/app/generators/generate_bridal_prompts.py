
bridal_keywords = [
    "wedding dress", "bridal gown", "bridal accessories",
    "veils", "mother of the bride", "bridal party",
    "bridal accessories", "bridesmaids"
]

prom_keywords = [
    "sherri hill prom dresses", "ball gown prom", "prom dress trends 2025",
    "prom accessories", "evening prom dress", "pagent dresses",
    "huge selection", "bellevue"
]

store_name = "Bridal Palace Bellevue"

def generate_prompts(keywords):
    prompts = []
    for kw in keywords:
        prompts.append(f"{kw} — Step into elegance — {store_name} has you covered!")
        prompts.append(f"{kw} — Your perfect dress awaits at {store_name}!")
        prompts.append(f"{kw} — Discover your dream dress today at {store_name}!")
    return prompts

if __name__ == "__main__":
    all_keywords = bridal_keywords + prom_keywords
    all_prompts = generate_prompts(all_keywords)
    for prompt in all_prompts:
        print(prompt)
