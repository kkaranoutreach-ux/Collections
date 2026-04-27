"""Prompt construction for 4-5 Amazon-style image variants."""

from __future__ import annotations

from .guidelines import BASE_GUIDELINES, get_variant_templates


def build_prompts(product_name: str, category: str, variants: int = 5) -> list[str]:
    if variants < 4 or variants > 5:
        raise ValueError("variants must be 4 or 5")

    templates = get_variant_templates(category)[:variants]
    baseline = " ".join(BASE_GUIDELINES)

    prompts: list[str] = []
    for idx, template in enumerate(templates, start=1):
        prompts.append(
            (
                f"Variant {idx} for Amazon listing of '{product_name}'. "
                f"{template} "
                f"Guidelines: {baseline} "
                "Photorealistic, high-resolution, ecommerce-ready."
            )
        )
    return prompts
