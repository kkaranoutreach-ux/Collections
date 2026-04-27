"""Image generation service that accepts one source image and returns 4-5 outputs."""

from __future__ import annotations

import base64
import os
from pathlib import Path
from typing import Iterable

from openai import OpenAI

from .prompt_builder import build_prompts


class AmazonImageGenerator:
    def __init__(self, model: str = "gpt-image-1") -> None:
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = model

    def generate_from_image(
        self,
        input_image_path: str | Path,
        product_name: str,
        category: str,
        variants: int = 5,
        output_dir: str | Path = "output_examples",
    ) -> list[Path]:
        prompts = build_prompts(product_name=product_name, category=category, variants=variants)
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        with open(input_image_path, "rb") as img_file:
            image_bytes = img_file.read()

        generated: list[Path] = []
        for i, prompt in enumerate(prompts, start=1):
            result = self.client.images.edit(
                model=self.model,
                image=image_bytes,
                prompt=prompt,
                size="1024x1024",
            )
            image_b64 = result.data[0].b64_json
            file_path = output_path / f"{category.lower()}_{i}.png"
            file_path.write_bytes(base64.b64decode(image_b64))
            generated.append(file_path)
        return generated



def save_prompts_only(product_name: str, category: str, variants: int = 5) -> Iterable[str]:
    """Utility mode when API key is unavailable: returns ready-to-use prompts only."""
    return build_prompts(product_name=product_name, category=category, variants=variants)
