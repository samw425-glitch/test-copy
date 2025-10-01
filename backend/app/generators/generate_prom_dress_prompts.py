import itertools
import json

templates = {
    "email": [
        "Write an email subject line promoting {product} for PROM to {audience} highlighting {feature} and prompting them to {cta}.",
        "Create an email for {audience} about {product} for PROM, showcasing {benefit}, and include a strong call-to-action to {cta}.",
        "Generate a marketing email featuring {product} for PROM with {feature} to solve {pain_point} for {audience}, urging them to {cta}."
    ],
    "ads": [
        "Write a Facebook ad for {product} for PROM targeting {audience} that emphasizes {feature} and encourages {cta}.",
        "Create an Instagram ad highlighting {product} for PROM benefits for {audience}, addressing {pain_point}, and including {cta}.",
        "Generate a short ad copy about {product} for PROM for {audience} emphasizing {benefit} and a call-to-action to {cta}."
    ]
}

products = ["elegant prom dress", "sparkly prom gown", "modern evening dress", "classic A-line prom dress"]
audiences = ["high school seniors", "prom attendees", "teen fashion enthusiasts", "parents buying prom dresses"]
features = ["stunning design", "comfortable fit", "custom tailoring", "high-quality fabrics"]
benefits = ["feels confident", "looks elegant", "makes a lasting impression", "perfect for prom night photos"]
pain_points = ["limited size options", "uncomfortable dresses", "outdated styles", "difficulty finding the right fit"]
ctas = ["book a fitting today", "shop now", "reserve your dress", "visit Bridal Palace Bellevue"]
tones = ["friendly", "professional", "persuasive", "engaging", "informative", "playful"]

def generate_prom_dress_prompts():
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

def main():
    prompts = generate_prom_dress_prompts()
    print(f"Generated {len(prompts)} Bridal Palace Bellevue PROM dress marketing prompts.")

    with open("prom_dress_prompts.json", "w") as f:
        json.dump(prompts, f, indent=2)

    with open("prom_dress_prompts.txt", "w") as f:
        for p in prompts:
            f.write(p + "\n")

    print("Prompts saved to prom_dress_prompts.json and prom_dress_prompts.txt")

if __name__ == "__main__":
    main()
