"""Amazon-style listing image constraints and category-specific creative criteria."""

from __future__ import annotations

BASE_GUIDELINES = [
    "Use a clean pure-white background (#FFFFFF) for the main variant.",
    "Product should fill around 85% of the frame without clipping edges.",
    "Keep product sharp and in focus; avoid watermarks, logos, and text overlays.",
    "Preserve true-to-product color and material appearance.",
    "Use realistic lighting and soft shadows only when needed for depth.",
]

FASHION_VARIANTS = [
    "Main image: centered apparel item on pure white background.",
    "Detail close-up: fabric texture, stitching, zipper/buttons on white background.",
    "Lifestyle image: model wearing product in natural setting with soft daylight.",
    "Fit/reference image: front or side pose to communicate silhouette.",
    "Feature image: highlight utility (stretch, pockets, breathable fabric) without text.",
]

GADGET_VARIANTS = [
    "Main image: gadget centered on pure white background.",
    "Angle image: 3/4 perspective to show shape and build quality.",
    "Ports/buttons close-up: clear view of I/O and controls.",
    "In-use lifestyle image: gadget used in realistic desk/home scenario.",
    "Scale/context image: gadget next to a common object for size reference.",
]


def get_variant_templates(category: str) -> list[str]:
    cat = category.strip().lower()
    if cat == "fashion":
        return FASHION_VARIANTS
    if cat == "gadgets":
        return GADGET_VARIANTS
    raise ValueError("category must be either 'fashion' or 'gadgets'")
