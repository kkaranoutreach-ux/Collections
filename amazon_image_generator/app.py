"""FastAPI app for uploading one image and generating 4-5 compliant variants."""

from __future__ import annotations

import tempfile
from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, UploadFile

from .generator import AmazonImageGenerator, save_prompts_only

app = FastAPI(title="Amazon Listing Image Generator")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/generate")
async def generate(
    image: UploadFile = File(...),
    product_name: str = Form(...),
    category: str = Form(...),
    variants: int = Form(5),
    prompts_only: bool = Form(False),
) -> dict:
    try:
        suffix = Path(image.filename or "upload.png").suffix or ".png"
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(await image.read())
            tmp_path = Path(tmp.name)

        if prompts_only:
            prompts = list(save_prompts_only(product_name, category, variants))
            return {"mode": "prompts_only", "prompts": prompts}

        generator = AmazonImageGenerator()
        outputs = generator.generate_from_image(
            input_image_path=tmp_path,
            product_name=product_name,
            category=category,
            variants=variants,
        )
        return {
            "mode": "generated",
            "files": [str(path) for path in outputs],
        }
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=f"generation failed: {exc}") from exc
