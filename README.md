# Amazon Guideline Image Generator

Ye project ek uploaded product image se **4-5 Amazon-style variants** generate karta hai.
Aap `fashion` aur `gadgets` ke liye alag prompt logic use kar sakte ho.

## Features
- Single image upload input
- Category-specific prompt sets:
  - `fashion`
  - `gadgets`
- 4 ya 5 variants generate karne ka option
- Amazon-style constraints baked-in (white background, clean framing, no text/watermark)
- `prompts_only` mode for testing without API calls

## Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
export OPENAI_API_KEY="your_key_here"
```

## Run API
```bash
uvicorn amazon_image_generator.app:app --reload --port 8000
```

## Example request
```bash
curl -X POST "http://127.0.0.1:8000/generate" \
  -F "image=@sample_product.jpg" \
  -F "product_name=Slim Fit Denim Jacket" \
  -F "category=fashion" \
  -F "variants=5" \
  -F "prompts_only=true"
```

`prompts_only=false` karoge to generated images `output_examples/` folder mein save hongi.

## Notes
- Ye implementation OpenAI image edit model (`gpt-image-1`) use karta hai.
- Production mein aap logging, retries, moderation, and queueing add karo.
