#!/usr/bin/env python3
import json
from collections import defaultdict
import re
import os

PROMPTS_FILE = "affiliate_prompts.json"
BATCH_PREVIEW = 10

CATEGORIES = {
    "hosting": ["hosting", "server", "domain", "cloud", "vps", "web host"],
    "affiliate": ["affiliate", "commission", "earn", "referral", "partner", "income"],
    "social media": ["social media", "post", "tweet", "instagram", "facebook", "linkedin", "tiktok"],
    "startup": ["startup", "launch", "tech", "innovation", "venture", "funding"],
    "email marketing": ["email", "newsletter", "campaign", "mailing list", "mailchimp", "convertkit"],
    "seo": ["seo", "search engine", "ranking", "google", "keywords"],
    "ecommerce": ["ecommerce", "shop", "store", "product", "sales", "checkout"]
}

if not os.path.exists(PROMPTS_FILE):
    print(f"❌ File '{PROMPTS_FILE}' not found!")
    exit(1)

with open(PROMPTS_FILE, "r") as f:
    prompts = json.load(f)

grouped_prompts = defaultdict(list)
prompt_categories = defaultdict(list)

for prompt in prompts:
    matched = set()
    for cat, keywords in CATEGORIES.items():
        for kw in keywords:
            if re.search(r'\b' + re.escape(kw) + r'\b', prompt.lower()):
                grouped_prompts[cat].append(prompt)
                matched.add(cat)
                break
    if len(matched) > 1:
        grouped_prompts["multiple"].append(prompt)
    elif len(matched) == 0:
        grouped_prompts["other"].append(prompt)
    prompt_categories[prompt] = list(matched)

print(f"\n✅ Categorized {len(prompts)} prompts:")
for cat, items in grouped_prompts.items():
    print(f"  {cat}: {len(items)} prompts")
    for i, p in enumerate(items[:BATCH_PREVIEW], 1):
        print(f"    {i}. {p}")
    if len(items) > BATCH_PREVIEW:
        print(f"    ...({len(items)-BATCH_PREVIEW} more)")

OUTPUT_FILE = "grouped_prompts.json"
with open(OUTPUT_FILE, "w") as f:
    json.dump(grouped_prompts, f, indent=2)
print(f"\n📂 Grouped prompts saved to '{OUTPUT_FILE}'")
