from amazon_image_generator.prompt_builder import build_prompts


def test_build_prompts_fashion_returns_five():
    prompts = build_prompts("Men Linen Shirt", "fashion", 5)
    assert len(prompts) == 5
    assert "Variant 1" in prompts[0]
    assert "pure-white background" in prompts[0]


def test_build_prompts_gadgets_returns_four():
    prompts = build_prompts("Bluetooth Earbuds", "gadgets", 4)
    assert len(prompts) == 4


def test_build_prompts_invalid_category_raises():
    try:
        build_prompts("X", "beauty", 4)
    except ValueError as exc:
        assert "category must" in str(exc)
    else:
        raise AssertionError("ValueError expected")
