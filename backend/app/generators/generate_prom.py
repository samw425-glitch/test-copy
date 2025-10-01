import requests

API_URL = "http://localhost:8080/generate"
PROMPT_FILE = "prom_prompts_20250928_143454.txt"  

with open(PROMPT_FILE, "r", encoding="utf-8") as f:
    prompts = f.read().split("\n\n")

for i, prompt in enumerate(prompts, start=1):
    response = requests.post(API_URL, json={"prompt": prompt})
    if response.status_code == 200:
        content = response.json().get("content", "")
        with open(f"generated_post_{i}.txt", "w", encoding="utf-8") as f_out:
            f_out.write(content)
        print(f"✅ Generated post {i}")
    else:
        print(f"❌ Failed to generate post {i}: {response.text}")
