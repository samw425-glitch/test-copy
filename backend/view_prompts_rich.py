import sqlite3
from rich.console import Console
from rich.table import Table
from rich.text import Text

DB_FILE = "prompts.db"
MAX_PROMPTS = 50  
GOOD_THRESHOLD = 3    
MEDIUM_THRESHOLD = 1  

CATEGORIES = [
    "hosting", "bridal", "affiliate", "social_media",
    "email_marketing", "ecommerce", "startup", "seo", "other"
]
console = Console()

conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

table = Table(title="Prompt Overview", show_lines=True)
table.add_column("Category", style="bold cyan", no_wrap=True)
table.add_column("Score", style="bold")
table.add_column("Prompt", style="white")

for category in CATEGORIES:
    cursor.execute("SELECT prompt, score FROM prompts WHERE category=? LIMIT ?", (category, MAX_PROMPTS))
    prompts = cursor.fetchall()
    
    if not prompts:
        continue
    
    for prompt_text, score in prompts:
        if score >= GOOD_THRESHOLD:
            score_color = "green"
        elif score >= MEDIUM_THRESHOLD:
            score_color = "yellow"
        else:
            score_color = "red"
        
        table.add_row(
            category,
            f"[{score_color}]{score}[/{score_color}]",
            prompt_text[:150] + ("..." if len(prompt_text) > 150 else "")
        )

console.print(table)

conn.close()
