import itertools

OUTPUT_FILE = "/home/samunbunto/grandslam/backend/scripts/prom_bridal_prompts.txt"


prom_keywords = [
    "Strapless prom dress", "Prom dress trends 2025", "Ball gown prom",
    "Prom dress photo shoot", "Prom dress ideas for teens", "Classic prom dress",
    "Beaded prom dress", "Prom dress reviews", "Prom dress clearance",
    "Mermaid prom dress", "Luxury prom dresses", "Prom accessories",
    "Short prom dress", "Prom dress shopping tips", "Evening prom dress",
    "Formal prom dress", "Prom clutch", "Prom dress checklist",
    "Sparkly prom dresses", "Glamorous prom look", "Prom shoes",
    "Off-shoulder prom dress", "Chiffon prom dress", "A-line prom dress",
    "Prom fashion inspiration", "Prom dress boutique", "Prom hairstyles",
    "Prom dress patterns", "Tulle prom dress", "Prom dress colors 2025",
    "Prom night outfit ideas", "Elegant prom dresses", "Prom dress deals",
    "Prom dress must-haves", "Prom makeup tips", "Vintage prom dress",
    "Two-tone prom dress", "Prom dress online shopping", "Modern prom dress",
    "Prom dress styles", "Prom dress inspiration", "Affordable prom dresses",
    "Sequined prom dress", "Lace prom dress", "Backless prom dress"
]

bridal_keywords = [
    "Wedding dress", "Bridal gown", "Lace wedding dress", "Mermaid bridal gown",
    "Ball gown wedding dress", "Bridal accessories", "Bridal shoes",
    "Bridal hair ideas", "Bridal makeup tips", "Bridal bouquet ideas",
    "Bridal trends 2025", "Affordable bridal dresses", "Luxury bridal gowns",
    "Bridal photo shoot", "Bridal veil styles", "Bridal party dresses",
    "Bridal jewelry", "Bridal dress clearance", "Bridal gown shopping tips",
    "Elegant wedding dresses"
]


ctas = [
    "Step into elegance — Bridal Palace Bellevue has you covered!",
    "Your perfect dress awaits at Bridal Palace Bellevue!",
    "Discover your dream dress today!",
    "Shop now at Bridal Palace Bellevue!",
    "Make your day unforgettable — visit Bridal Palace Bellevue!",
    "Turn heads with a dress from Bridal Palace Bellevue!"
]


with open(OUTPUT_FILE, "w") as f:
    count = 0
    
    for keyword, cta in itertools.product(prom_keywords + bridal_keywords, ctas):
        f.write(f"{keyword} — {cta}\n")
        count += 1
        if count >= 20000:  
            break

print(f"Generated {count} prompts and saved to {OUTPUT_FILE}")
