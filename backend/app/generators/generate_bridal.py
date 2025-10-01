from openai import OpenAI
import json

client = OpenAI()

topics = ["say yes to the dress", "Seattle Weddings", "make a appointment", "Bridal Palace Bellevue"]

prompts = []
for topic in topics:
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an expert affiliate content strategist."},
            {"role": "user", "content": f"Create 5 high-converting affiliate marketing prompts for {topic}."}
        ]
    )
    prompts.append({topic: resp.choices[0].message.content})

with open("bridal_prompts.json", "w") as f:
    json.dump(prompts, f, indent=2)

print("Generated bridal prompts saved to bridal_prompts.json")
