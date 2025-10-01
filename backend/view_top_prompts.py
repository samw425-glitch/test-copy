import sqlite3
from rich.console import Console
from rich.table import Table

DB_FILE = "prompts.db"
LIMIT_PER_CATEGORY = 20

console = Console()

def fetch_prompts(db_file):
    with sqlite3.connect(db_file) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT DISTINCT category FROM prompts;")
        categories = [row[0] for row in cursor.fetchall()]

        data = {}
        for cat in categories:
            cursor.execute(
                "SELECT prompt, score FROM prompts WHERE category=? ORDER BY score DESC LIMIT ?;",
                (cat, LIMIT_PER_CATEGORY)
            )
            data[cat] = cursor.fetchall()
    return data

def display_prompts(prompts_data):
    for category, prompts in prompts_data.items():
        table = Table(title=f"Category: {category} (Top {LIMIT_PER_CATEGORY})")
        table.add_column("Score", style="bold green")
        table.add_column("Prompt", style="white")

        for prompt, score in prompts:
            style = "bold yellow" if score >= 5 else "white"
            table.add_row(str(score), prompt, style=style)

        console.print(table)
        console.print("\n")

if __name__ == "__main__":
    prompts_data = fetch_prompts(DB_FILE)
    display_prompts(prompts_data)
