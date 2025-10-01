import json
import itertools

templates = {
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

products = ["sherri hill prom dresses", "tuxedos", "mother of the bride", "accessories", "huge selection", "jewlery"]
audiences = ["homecoming", "pagents", "moms with daughters", "parents", "content creators", "high school students"]
features = ["Best selection", "easy", "fun", "quality"]
benefits = ["save money", "look great", "trusted", "easy to find", "eager to help", "stylish"]
pain_points = ["need a dress", "want a sherri hill dress"]
ctas = ["visit out store", "come see our huge selection", "try on different styles", "find your dress", "bring your friends too"]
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

def main():
    affiliate_prompts = generate_affiliate_prompts()
    print(f"Generated {len(affiliate_prompts)} affiliate marketing prompts.")

    with open("affiliate_prompts.json", "w") as f:
        json.dump(affiliate_prompts, f, indent=2)

    with open("affiliate_prompts.txt", "w") as f:
        for p in affiliate_prompts:
            f.write(p + "\n")

    print("Prompts saved to prom_prompts.json and prom_prompts.txt")

if __name__ == "__main__":
    main()
