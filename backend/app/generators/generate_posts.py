
from backend.generate_prompts import generate_post  

def generate_affiliate_prompts(prompt: str) -> str:
    """
    Calls the actual Bridal Palace content generator in generate_prompts.py.
    """
    return generate_post(prompt)
