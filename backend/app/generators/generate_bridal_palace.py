"""
Generate Bridal Palace Bellevue social media content prompts with CTAs,
hashtags, and emojis included. Perfect for Instagram/TikTok/Facebook/Pinterest.
Outputs: bridal_palace_prompts.json
"""

from openai import OpenAI
import json

client = OpenAI()

topics = [
    "wedding dresses", "bridal gowns", "lace wedding dresses", "satin wedding dresses",
    "ball gown bridal dress", "mermaid wedding gown", "A-line bridal dress",
    "boho wedding dresses", "plus size bridal gowns", "petite wedding dresses",
    "designer bridal gowns", "affordable wedding dresses", "custom wedding dress",
    "vintage wedding dresses", "modern wedding gowns", "wedding veils",
    "cathedral length veil", "bridal hair accessories", "wedding tiaras",
    "bridal jewelry sets", "diamond wedding bands", "rose gold engagement rings",
    "sapphire engagement rings", "wedding shoes bridal heels", "bridal clutch purse",
    "bridesmaid dresses", "mother of the bride dresses", "flower girl dresses",
    "bridal robes", "bridal lingerie", "bridal shapewear", "wedding dress alterations",
    "bridal boutiques Seattle", "bridal boutiques New York", "bridal boutiques Los Angeles",
    "bridal trunk shows", "wedding dress sample sales", "bridal makeup services",
    "bridal hair trials", "bridal manicure packages", "wedding photographers",
    "Seattle wedding photographer", "destination wedding photographer",
    "wedding videography services", "bridal bouquet ideas", "wedding florist packages",
    "luxury wedding venues", "barn wedding venues", "beach wedding venues",
    "Seattle wedding venues", "Las Vegas wedding venues", "destination weddings",
    "elopement packages", "wedding planners near me", "day-of wedding coordinator",
    "full service wedding planner", "wedding rentals", "wedding decor ideas",
    "wedding centerpieces", "wedding invitations", "bridal shower invitations",
    "save the date cards", "wedding thank you cards", "custom wedding favors",
    "personalized wedding gifts", "bridal shower games", "bachelorette party ideas",
    "honeymoon packages", "luxury honeymoon resorts", "all-inclusive honeymoon",
    "bridal registry", "Zola wedding registry", "Amazon wedding registry",
    "wedding budget planning", "wedding day emergency kit"
]

all_prompts = []

for topic in topics:
    print(f"🔹 Generating prompts for: {topic} ...")
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a social media strategist creating modern, high-converting content. "
                        "Focus on promoting Bridal Palace Bellevue with fresh CTAs, branding, emojis, and hashtags. "
                        "Think Instagram, TikTok, Facebook, and Pinterest campaigns."
                    )
                },
                {
                    "role": "user",
                    "content": (
                        f"Generate 20 short social media posts about '{topic}', promoting Bridal Palace Bellevue. "
                        f"Each should include: (1) a catchy line, (2) a strong CTA like 'Book now,' 'Visit us today,' "
                        f"or 'Follow Bridal Palace Bellevue,' (3) relevant emojis, and (4) a set of 5-7 trending bridal hashtags."
                    )
                }
            ]
        )
        content = resp.choices[0].message.content
        all_prompts.append({topic: content})
    except Exception as e:
        print(f"❌ Error generating for {topic}: {e}")

# Save output
output_file = "bridal_palace_prompts.json"
with open(output_file, "w") as f:
    json.dump(all_prompts, f, indent=2)

print(f"\n✅ Generated {len(all_prompts)} Bridal Palace Bellevue keyword prompt sets, saved to {output_file}")
