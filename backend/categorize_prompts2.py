import json
from collections import defaultdict
import re
from pathlib import Path
from typing import List, Dict, Tuple
import logging
from datetime import datetime
import argparse
import sqlite3
import uuid

PROMPTS_FILE_JSON = "affiliate_prompts.json"  
OUTPUT_DIR = "grouped_prompts"               
SUMMARY_FILE = "prompt_summary.txt"          
LOG_FILE = "prompt_processor.log"            
DB_FILE = "prompts.db"                        

CATEGORIES = {
    "hosting": {
        "keywords": ["hosting", "internet", "web", "server", "cloud", "domain", "vps", "host", "website", "ssl"],
        "priority": 1
    },
    "bridal": {
        "keywords": ["bridal", "wedding", "bride", "groom", "ceremony", "bouquet", "veil", "bridesmaid", "reception", "honeymoon"],
        "priority": 2
    },
    "affiliate_marketing": {
        "keywords": ["affiliate", "commission", "referral", "partner", "promotion", "affiliate marketing", "referral program", "commission rate"],
        "priority": 1
    },
    "social_media": {
        "keywords": ["social media", "post", "tweet", "instagram", "linkedin", "facebook", "twitter", "tiktok", "hashtag", "viral"],
        "priority": 2
    },
    "email_marketing": {
        "keywords": ["email", "newsletter", "mailing", "campaign", "subscriber", "email marketing", "open rate", "click rate", "mailchimp"],
        "priority": 2
    },
    "ecommerce": {
        "keywords": ["shop", "store", "product", "sale", "checkout", "cart", "ecommerce", "e-commerce", "payment", "shipping"],
        "priority": 1
    },
    "other": {
        "keywords": [],
        "priority": 999
    }
}

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(LOG_FILE, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)

logger = setup_logging()

def clean_text(text: str) -> str:
    text = re.sub(r'[^\w\s]', ' ', text.lower())
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def calculate_match_score(prompt: str, keywords: List[str]) -> int:
    prompt_clean = clean_text(prompt)
    score = 0
    for keyword in keywords:
        matches = len(re.findall(rf'\b{re.escape(keyword)}\b', prompt_clean))
        score += matches * 2
        if matches == 0 and keyword in prompt_clean:
            score += 1
    return score

def categorize_prompt(prompt: str) -> Tuple[str, int]:
    best_category = "other"
    best_score = 0
    for category, config in CATEGORIES.items():
        if category == "other":
            continue
        score = calculate_match_score(prompt, config["keywords"])
        if score > best_score:
            best_score = score
            best_category = category
    return best_category, best_score

def load_prompts(file_path: str) -> List[str]:
    path = Path(file_path)
    if not path.exists():
        logger.error(f"Input file does not exist: {file_path}")
        raise FileNotFoundError(f"{file_path} not found.")
    
    with open(path, "r", encoding="utf-8") as f:
        prompts = json.load(f)
    if not isinstance(prompts, list):
        raise ValueError("JSON file should contain a list of prompts")
    logger.info(f"Loaded {len(prompts)} prompts from {file_path}")
    return prompts
def init_db(db_path: str):
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS runs (
                run_id TEXT PRIMARY KEY,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS prompts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id TEXT,
                category TEXT,
                prompt TEXT,
                score INTEGER,
                FOREIGN KEY (run_id) REFERENCES runs(run_id)
            );
        """)
        conn.commit()
    logger.info(f"Database initialized at {db_path}")

def insert_run(cursor) -> str:
    run_id = str(uuid.uuid4())
    cursor.execute("INSERT INTO runs (run_id) VALUES (?)", (run_id,))
    return run_id

def insert_prompt(cursor, run_id: str, category: str, prompt: str, score: int):
    cursor.execute(
        "INSERT INTO prompts (run_id, category, prompt, score) VALUES (?, ?, ?, ?)",
        (run_id, category, prompt, score)
    )

def save_grouped_prompts(grouped_data: Dict, output_dir: Path, include_scores: bool = False):
    for category, prompts in grouped_data.items():
        filename = output_dir / f"{category}_prompts.json"
        save_data = [{"prompt": p, "score": s} for p, s in prompts] if include_scores else [p for p, _ in prompts]
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(save_data, f, indent=2, ensure_ascii=False)
        logger.info(f"Saved {len(prompts)} prompts to {filename}")
def main():
    parser = argparse.ArgumentParser(description="Categorize prompts into groups")
    parser.add_argument("--input", default=PROMPTS_FILE_JSON, help="Input JSON file containing prompts")
    parser.add_argument("--output", default=OUTPUT_DIR, help="Output directory for grouped prompts")
    parser.add_argument("--include-scores", action="store_true", help="Include match scores in output")
    args = parser.parse_args()

    try:
        logger.info("Starting prompt categorization process")
        prompts = load_prompts(args.input)
        if not prompts:
            logger.warning("No prompts found. Exiting.")
            return

        output_dir = Path(args.output)
        output_dir.mkdir(parents=True, exist_ok=True)

        grouped_prompts = defaultdict(list)

        
        with sqlite3.connect(DB_FILE) as conn:
            cursor = conn.cursor()
            init_db(DB_FILE)
            run_id = insert_run(cursor)

            for prompt in prompts:
                category, score = categorize_prompt(prompt)
                grouped_prompts[category].append((prompt, score))
                insert_prompt(cursor, run_id, category, prompt, score)
                logger.debug(f"Inserted prompt [{category}] score={score}")  

            conn.commit()

        save_grouped_prompts(grouped_prompts, output_dir, args.include_scores)
        logger.info(f"Categorization complete. Results saved in {output_dir}")

    except Exception as e:
        logger.error(f"Processing failed: {e}")
        raise

if __name__ == "__main__":
    main()
