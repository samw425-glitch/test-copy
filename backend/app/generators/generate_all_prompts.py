
import os
import random

OUTPUT_DIR = os.path.expanduser("~/grandslam/backend/generated")
os.makedirs(OUTPUT_DIR, exist_ok=True)

bridal_keywords = [
    "wedding dress", "bridal gown", "bridal veil", "bridal bouquet", "bridal shoes",
    "bridal accessories", "bridal jewelry", "bridal hairstyle", "bridal makeup",
    "bridal photoshoot", "bridal trends", "bridal inspiration", "bridal fashion",
    "bridal shopping", "bridal elegance", "bridal chic", "bridal luxury",
    "bridal designer", "bridal boutique", "bridal collection", "bridal clearance",
    "bridal must-haves", "bridal guide", "bridal checklist", "bridal online shopping",
    "bridal fittings", "bridal custom", "bridal unique", "bridal classic", "bridal glamour",
    "bridal modern", "bridal romantic", "bridal vintage", "bridal sparkly", "bridal lace",
    "bridal satin", "bridal tulle", "bridal mermaid", "bridal a-line", "bridal ball gown",
    "bridal off-shoulder", "bridal strapless", "bridal beaded", "bridal chiffon",
    "bridal trends 2025", "bridal event", "bridal ideas", "bridal inspiration 2025", "bridal luxury collection"
]

prom_keywords = [
    "prom dress", "ball gown prom", "mermaid prom dress", "evening prom dress",
    "short prom dress", "luxury prom dress", "sparkly prom dress", "prom accessories",
    "prom shoes", "prom hairstyles", "prom fashion inspiration", "prom makeup tips",
    "prom dress colors 2025", "prom dress patterns", "prom dress trends", "prom dress ideas",
    "prom dress boutique", "prom night outfit ideas", "prom dress clearance",
    "prom dress deals", "prom dress guide", "prom dress checklist", "prom dress reviews",
    "formal prom dress", "classic prom dress", "designer prom dress", "prom clutch",
    "off-shoulder prom dress", "strapless prom dress", "chiffon prom dress", "a-line prom dress",
    "tulle prom dress", "two-tone prom dress", "prom fashion trends", "glamorous prom look",
    "modern prom dress", "prom dress inspiration", "prom dress online shopping",
    "prom dress must-haves", "prom dresses for teens", "prom photoshoot ideas",
    "prom hairstyles 2025", "prom fashion ideas", "evening gown prom", "prom elegance",
    "prom glam", "prom luxury collection", "prom sparkling gown", "prom trends 2025"
]

hosting_keywords = [
    "web hosting", "cloud hosting", "managed hosting", "shared hosting",
    "dedicated server", "VPS hosting", "reseller hosting", "hosting plans",
    "fast hosting", "secure hosting", "reliable hosting", "affordable hosting",
    "hosting provider", "website hosting", "hosting features", "unlimited bandwidth",
    "SSD hosting", "green hosting", "best hosting 2025", "hosting comparison",
    "hosting guide", "hosting tips", "hosting deals", "hosting discounts",
    "business hosting", "startup hosting", "ecommerce hosting", "small business hosting",
    "enterprise hosting", "hosting reviews", "hosting performance", "hosting uptime",
    "hosting support", "managed WordPress hosting", "cPanel hosting", "Plesk hosting",
    "cloud VPS", "dedicated hosting plans", "fast server hosting", "scalable hosting",
    "hosting security", "SSL hosting", "domain hosting", "affordable VPS",
    "premium hosting", "hosting packages", "reliable server hosting", "eco-friendly hosting", "high-speed hosting"
]

affiliate_keywords = [
    "affiliate marketing", "affiliate programs", "affiliate products", "affiliate deals",
    "affiliate networks", "affiliate tips", "affiliate guides", "affiliate tools",
    "affiliate resources", "affiliate strategy", "affiliate revenue", "affiliate sales",
    "affiliate links", "affiliate tracking", "affiliate dashboard", "affiliate commission",
    "affiliate promotions", "affiliate blog", "affiliate website", "affiliate success",
    "affiliate income", "affiliate campaigns", "affiliate content", "affiliate niche",
    "affiliate growth", "affiliate platform", "affiliate opportunities", "affiliate offers",
    "affiliate partnerships", "affiliate business", "affiliate marketing tips", "affiliate strategies",
    "affiliate marketing guide", "affiliate marketing tools", "affiliate networks 2025",
    "affiliate program list", "affiliate marketing ideas", "affiliate promotion tips",
    "affiliate email marketing", "affiliate SEO", "affiliate marketing success", "affiliate monetization",
    "affiliate blog posts", "affiliate content ideas", "affiliate product reviews", "affiliate optimization",
    "affiliate tracking software", "affiliate link building", "affiliate marketing campaigns", "affiliate marketing trends"
]

cta_templates = [
    "Discover your {keyword} today!",
    "Step into the best {keyword}!",
    "Shop now for {keyword}!",
    "Make it unforgettable with {keyword}!",
    "Turn heads with {keyword}!"
]

def generate_prompts(keywords, num_prompts=10000):
    prompts = []
    for _ in range(num_prompts):
        kw = random.choice(keywords)
        template = random.choice(cta_templates)
        prompts.append(template.format(keyword=kw))
    return prompts

def save_prompts(prompts, filename):
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w") as f:
        for p in prompts:
            f.write(p + "\n")
    print(f"[✅] Saved {len(prompts)} prompts to {path}")

if __name__ == "__main__":
    print("[🔹] Generating prompts...")

    save_prompts(generate_prompts(bridal_keywords, 10000), "prompts_bridal.txt")
    save_prompts(generate_prompts(prom_keywords, 10000), "prompts_prom.txt")
    save_prompts(generate_prompts(hosting_keywords, 10000), "prompts_hosting.txt")
    save_prompts(generate_prompts(affiliate_keywords, 10000), "prompts_affiliate.txt")

    print("[🎉] All prompts generated successfully!")
