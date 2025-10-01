
from fastapi import APIRouter, Query
from typing import List
from scripts.generate_prom_dress_prompts import generate_prom_dress_prompts

router = APIRouter(
    prefix="/prom-dress",
    tags=["Prom Dresses"]
)

@router.get("/generate", response_model=List[str])
def generate_prom_dress_content(
    prompt: str = Query(None, description="Optional prompt to customize the content")
):
    """
    Generate PROM dress marketing prompts for Bridal Palace Bellevue.
    If a custom prompt is provided, it will be included in the output.
    """
    prompts = generate_prom_dress_prompts()

    if prompt:
        prompts = [f"{prompt} — {p}" for p in prompts]

    return prompts
