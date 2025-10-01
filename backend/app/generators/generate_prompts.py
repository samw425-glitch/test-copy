import json
import itertools

templates = {
    "social_media": [
        "Write a {tone} social media post promoting {product} to {audience} that highlights {feature} and encourages them to {cta}.",
        "Create an Instagram caption for {product}, targeting {audience}, showing how it solves {pain_point} and includes a call-to-action to {cta}.",
        "Generate a Facebook post about {product} for {audience} with {benefit} and a suggestion to {cta}."
    ],
    "blog": [
        "Write a {tone} blog introduction about {product} for {audience}, emphasizing {feature} and including a call-to-action to {cta}.",
        "Generate 5 blog ideas focused on {product} and {pain_point} for {audience}, with affiliate links to {cta}.",
        "Create a blog outline covering {product}, {benefit}, and {feature} for {audience}, ending with {cta}."
    ],
    "email": [
        "Write an email subject line promoting {product} to {audience} highlighting {feature} and prompting them to {cta}.",
        "Create an email for {audience} about {product}, showcasing {benefit}, and include a strong call-to-action to {cta}.",
        "Generate a marketing email featuring {product} with {feature} to solve {pain_point} for {audience}, urging them to {cta}."
    ],
    "ads": [
        "Write a Google ad for {product} targeting {audience} that emphasizes {feature} and encourages {cta}.",
        "Create a Facebook ad highlighting {product} benefits for {audience}, addressing {pain_point}, and including {cta}.",
        "Generate a short ad copy about {product} for {audience} emphasizing {benefit} and a call-to-action to {cta}."
    ]
}

products = ["web hosting plan", "domain registration service", "SSL certificate", "managed WordPress hosting", "email marketing tool", "affiliate marketing software"]
audiences = ["small business owners", "tech startups", "bloggers", "e-commerce store owners", "content creators", "entrepreneurs"]
features = ["fast loading speed", "24/7 customer support", "easy setup", "secure transactions", "scalable plans", "affiliate commissions"]
benefits = ["saves time", "increases sales", "boosts SEO", "reduces downtime", "improves site security", "maximizes revenue"]
pain_points = ["slow website", "high hosting costs", "low traffic", "manual workflows", "complex setup", "low conversions"]
ctas = ["sign up now", "get your discount", "try for free", "claim your bonus", "start your affiliate journey today"]
tones = ["friendly", "professional", "persuasive", "engaging", "informative", "playful"]

def generate_affiliate_prompts():
    all_prompts = []

    for content_type, tpls in templates.items():
        for tpl in tpls:
            variables = {
                "product": products,
                "audience": audiences,
                "feature": features,
                "benefit": benefits,
                "pain_point": pain_points,
                "cta": ctas,
                "tone": tones
            }
            keys_in_tpl = [k for k in variables if f"{{{k}}}" in tpl]
            combos = itertools.product(*(variables[k] for k in keys_in_tpl))
            for combo in combos:
                mapping = dict(zip(keys_in_tpl, combo))
                prompt = tpl.format(**mapping)
                all_prompts.append(prompt)

    return all_prompts

affiliate_prompts = generate_affiliate_prompts()
print(f"Generated {len(affiliate_prompts)} affiliate marketing prompts.")

with open("affiliate_prompts.json", "w") as f:
    json.dump(affiliate_prompts, f, indent=2)

with open("affiliate_prompts.txt", "w") as f:
    for p in affiliate_prompts:
        f.write(p + "\n")

print("Prompts saved to affiliate_prompts.json and affiliate_prompts.txt")
