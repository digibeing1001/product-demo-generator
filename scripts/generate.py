#!/usr/bin/env python3
"""
Product Demo Generator v3.1 — Doubao Seedream Integration
Supports text-to-image, image-to-image (reference), and consistency chain mode.

Usage:
  # Check if API key is configured
  python generate.py --check-key

  # Save API key to config
  python generate.py --save-key "your-volcano-api-key"

  # Validate API key works
  python generate.py --validate-key

  # 文生图 (Text-to-Image) — no reference
  python generate.py --product "Plaud Note Pro" --style minimal --shot hero --pif "..."

  # 图生图 (Image-to-Image) — with user's reference
  python generate.py --product "Plaud Note Pro" --style minimal --shot hero --pif "..." --image "https://ref.png"

  # 一致性链路 (Consistency Chain) — using previous output as reference
  python generate.py --product "Plaud Note Pro" --style minimal --shot detail --pif "..." --image "https://prev-output.png" --chain
"""

import argparse
import base64
import json
import os
import re
import sys
import urllib.request
import urllib.error
from pathlib import Path
from typing import Optional


# ── Config ──────────────────────────────────────────────────────────────

CONFIG_PATH = Path(__file__).parent.parent / "templates" / "config.yaml"

DEFAULT_CONFIG = {
    "provider": "volcano",
    "endpoint": "https://ark.cn-beijing.volces.com/api/v3",
    "model": "Doubao-Seedream-5.0-lite",
    "api_key": "",
    "default_size": "2048x2048",
    "output_format": "png",
    "watermark": False,
    "response_format": "url",
    "output_dir": "./generated",
    "save_prompt": True,
    "scale": 0.5,
    "chain_scale": 0.35,
}


def load_config() -> dict:
    """Load config from templates/config.yaml with defaults."""
    config = dict(DEFAULT_CONFIG)
    # Override with env var if set
    env_key = os.environ.get("VOLCANO_API_KEY", "")
    if env_key:
        config["api_key"] = env_key

    if not CONFIG_PATH.exists():
        return config

    text = CONFIG_PATH.read_text(encoding="utf-8")
    for key in config:
        pattern = rf"^{key}:\s*(.+?)$"
        m = re.search(pattern, text, re.MULTILINE | re.IGNORECASE)
        if m:
            val = m.group(1).strip().strip('"').strip("'")
            if key in ("save_prompt", "watermark"):
                config[key] = val.lower() in ("true", "yes", "1")
            elif key in ("scale", "chain_scale"):
                config[key] = float(val)
            else:
                config[key] = val

    # Resolve env var references like ${VOLCANO_API_KEY}
    for key, val in config.items():
        if isinstance(val, str):
            config[key] = os.path.expandvars(val)

    # Env var takes precedence
    if env_key:
        config["api_key"] = env_key

    return config


def save_config_value(key: str, value: str) -> None:
    """Save a single config value to config.yaml, creating the file if needed."""
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)

    if CONFIG_PATH.exists():
        text = CONFIG_PATH.read_text(encoding="utf-8")
    else:
        text = "# Product Demo Generator Configuration v3.1\n\nimage_generation:\n"

    # Check if key already exists in file
    pattern = rf"^({key}):\s*(.+?)$"
    m = re.search(pattern, text, re.MULTILINE | re.IGNORECASE)
    if m:
        text = text.replace(m.group(0), f"{key}: \"{value}\"")
    else:
        # Add under image_generation section
        if "image_generation:" in text:
            text = text.replace("image_generation:", f"image_generation:\n  {key}: \"{value}\"", 1)
        else:
            text += f"\nimage_generation:\n  {key}: \"{value}\"\n"

    CONFIG_PATH.write_text(text, encoding="utf-8")


# ── API Key Management ──────────────────────────────────────────────────

def check_key() -> bool:
    """Check if API key is configured. Returns True if set."""
    config = load_config()
    return bool(config.get("api_key", "").strip())


def save_key(api_key: str) -> None:
    """Save API key to config file."""
    save_config_value("api_key", api_key)
    print(f"API key saved to {CONFIG_PATH}")


def validate_key() -> bool:
    """Validate that the API key works by making a minimal test call."""
    config = load_config()
    if not config.get("api_key"):
        print("ERROR: No API key configured.", file=sys.stderr)
        return False

    endpoint = config.get("endpoint", "").rstrip("/")
    url = f"{endpoint}/models"
    headers = {
        "Authorization": f"Bearer {config['api_key']}",
    }
    req = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            print("✅ API key is valid and working.")
            return True
    except urllib.error.HTTPError as e:
        if e.code == 401:
            print("❌ API key is invalid (401 Unauthorized).", file=sys.stderr)
        else:
            body = e.read().decode("utf-8", errors="ignore")
            print(f"⚠️ API returned HTTP {e.code}: {body[:200]}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"⚠️ Could not validate key: {e}", file=sys.stderr)
        # Don't fail hard — might be a network issue
        return False


# ── Prompt Building ─────────────────────────────────────────────────────

QUALITY_BOOSTERS = (
    "ultra-detailed, photorealistic, 8K resolution, professional product photography, "
    "sharp focus, accurate proportions, studio lighting, octane render, clean composition"
)

NEGATIVE_PROMPT = (
    "deformed, blurry, low quality, distorted proportions, extra elements, "
    "floating parts, unrealistic physics, watermark, text error, logo distortion, "
    "changed material, wrong color, inconsistent design"
)

STYLE_MODIFIERS = {
    "luxury": ", dramatic chiaroscuro lighting, deep charcoal gradient background, premium high-end editorial",
    "minimal": ", soft diffused studio light, pure white seamless background, clean Scandinavian Apple-style",
    "tech": ", cool blue rim light with warm fill, dark gradient background with subtle tech elements, futuristic cutting-edge",
    "natural": ", golden hour natural sunlight, soft-focus natural environment, warm lifestyle editorial",
}

SHOT_TEMPLATES = {
    "hero": (
        "Product photography hero shot, {product} as the central subject, "
        "front 3/4 angle (45 degrees from front-left), placed on a clean white matte surface, "
        "{quality_boosters}"
    ),
    "detail": (
        "Macro product detail shot, extreme close-up of a key feature on {product}, "
        "shallow depth of field, highlighting material texture, "
        "ultra-detailed, photorealistic, 8K resolution, macro product photography, "
        "studio lighting, material texture emphasis, octane render"
    ),
    "lifestyle": (
        "Lifestyle product photography, {product} in a realistic usage context, "
        "natural lighting, realistic environment, "
        "photorealistic, 8K resolution, editorial photography style, "
        "accurate scale, natural shadows"
    ),
    "reference": (
        "Product photography rendering, {product} matching the overall form factor and style shown in the reference image, "
        "transform into a photorealistic 3D product render, "
        "soft studio lighting with subtle rim light, clean composition, "
        "{quality_boosters}"
    ),
    "chain": (
        "Product photography, {product} identical to the reference image, "
        "same product with exact same materials, colors, shape and proportions, "
        "only the camera angle and scene have changed, "
        "{quality_boosters}"
    ),
}


def build_prompt(
    product: str,
    style: str,
    shot: str,
    pif: Optional[str] = None,
    has_reference: bool = False,
    is_chain: bool = False,
) -> str:
    """Build an optimized image generation prompt."""

    # Consistency chain mode takes priority
    if is_chain:
        template = SHOT_TEMPLATES["chain"]
    elif has_reference:
        template = SHOT_TEMPLATES.get("reference", SHOT_TEMPLATES["reference"])
    else:
        template = SHOT_TEMPLATES.get(shot, SHOT_TEMPLATES["hero"])

    base = template.format(product=product, quality_boosters=QUALITY_BOOSTERS)

    # Inject PIF if provided
    if pif:
        base = base.replace(f"{product}", f"{product}, {pif}", 1)

    # Append style modifier
    if style.lower() in STYLE_MODIFIERS:
        base += STYLE_MODIFIERS[style.lower()]

    # For chain mode, add extra negative to prevent product drift
    if is_chain:
        base += f". Negative: {NEGATIVE_PROMPT}, different product, changed shape, wrong proportions, color shift, material change"
    else:
        base += f". Negative: {NEGATIVE_PROMPT}"

    return base


# ── Image Input Handling ────────────────────────────────────────────────

def resolve_image_input(image_arg: str) -> object:
    """
    Parse the --image argument for Seedream API.
    
    Supports:
    - Comma-separated URLs
    - Single URL
    - Local file path → base64
    - Comma-separated mix
    """
    parts = [p.strip() for p in image_arg.split(",") if p.strip()]
    resolved = []

    for part in parts:
        if part.startswith("http://") or part.startswith("https://"):
            resolved.append(part)
        else:
            # Local file → base64
            path = Path(part)
            if not path.exists():
                print(f"WARNING: Image file not found: {part}", file=sys.stderr)
                continue
            suffix = path.suffix.lstrip(".").lower()
            mime_map = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg", "webp": "image/webp"}
            mime = mime_map.get(suffix, "image/png")
            b64 = base64.b64encode(path.read_bytes()).decode("utf-8")
            resolved.append(f"data:{mime};base64,{b64}")

    if not resolved:
        return None
    if len(resolved) == 1:
        return resolved[0]
    return resolved


# ── API Call ────────────────────────────────────────────────────────────

def generate_image(
    prompt: str,
    config: dict,
    image: object = None,
    is_chain: bool = False,
) -> Optional[dict]:
    """
    Call Doubao Seedream image generation API.
    Returns the full response dict or None on error.
    """
    endpoint = config.get("endpoint", "").rstrip("/")
    api_key = config.get("api_key", "")
    model = config.get("model", "Doubao-Seedream-5.0-lite")

    if not api_key:
        print("ERROR: VOLCANO_API_KEY not set. Run: python generate.py --save-key YOUR_KEY", file=sys.stderr)
        return None

    url = f"{endpoint}/images/generations"

    # ── Build payload ──
    payload = {
        "model": model,
        "prompt": prompt,
        "size": config.get("default_size", "2048x2048"),
        "output_format": config.get("output_format", "png"),
        "response_format": config.get("response_format", "url"),
        "watermark": config.get("watermark", False),
    }

    # Add reference image(s) if provided
    if image is not None:
        payload["image"] = image

        # Scale: lower for consistency chain, default for normal reference
        if is_chain:
            payload["scale"] = config.get("chain_scale", 0.35)
        else:
            payload["scale"] = config.get("scale", 0.5)

    # Model-specific parameters for 4.0/4.5
    model_lower = model.lower()
    if "4.0" in model_lower or "4.5" in model_lower:
        if "scale" not in payload:
            payload["scale"] = config.get("chain_scale" if is_chain else "scale", 0.35 if is_chain else 0.5)
        payload["force_single"] = True
        payload["optimize_prompt_options"] = {"mode": "standard"}

    # Provider config
    payload["extra_body"] = {
        "provider": {
            "enable_image_base64": False,
            "enable_image_origin_data": True,
        }
    }

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )

    # ── Logging ──
    mode = "一致性链路" if is_chain else ("图生图" if image else "文生图")
    print(f"[{mode}] Model: {model}", file=sys.stderr)
    if image:
        img_desc = image if isinstance(image, str) and len(image) < 100 else f"[{type(image).__name__}]"
        print(f"Reference: {img_desc}", file=sys.stderr)
    print(f"Scale: {payload.get('scale', 'N/A')}", file=sys.stderr)

    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if "data" in data and len(data["data"]) > 0:
                return data
            else:
                print(f"Unexpected response: {json.dumps(data, indent=2, ensure_ascii=False)[:500]}", file=sys.stderr)
                return None
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="ignore")
        print(f"HTTP Error {e.code}: {body[:500]}", file=sys.stderr)
        return None
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return None


# ── Save Results ────────────────────────────────────────────────────────

def save_result(data: dict, config: dict, product: str, shot: str, index: int, prompt: str) -> list:
    """Download and save generated images. Returns list of saved file paths + URLs."""
    output_dir = Path(config.get("output_dir", "./generated"))
    output_dir.mkdir(parents=True, exist_ok=True)

    slug = re.sub(r"[^\w\s-]", "", product).strip().replace(" ", "-")[:30]
    saved = []
    urls = []

    for i, item in enumerate(data.get("data", [])):
        img_url = item.get("url")
        b64 = item.get("b64_json")

        filename = f"{slug}-{shot}-{index}-{i+1}.{config.get('output_format', 'png')}"
        filepath = output_dir / filename

        if b64:
            raw = base64.b64decode(b64)
            filepath.write_bytes(raw)
            saved.append(str(filepath))
            print(f"Saved (base64): {filepath}")
        elif img_url:
            try:
                req = urllib.request.Request(img_url)
                with urllib.request.urlopen(req, timeout=60) as resp:
                    filepath.write_bytes(resp.read())
                saved.append(str(filepath))
                print(f"Saved (download): {filepath}")
            except Exception as e:
                print(f"Failed to download {img_url}: {e}", file=sys.stderr)
                saved.append(img_url)
        
        # Track URLs for consistency chain
        if img_url:
            urls.append(img_url)

        # Save prompt alongside image
        if config.get("save_prompt", True):
            prompt_file = output_dir / f"{slug}-{shot}-{index}-{i+1}-prompt.txt"
            prompt_file.write_text(prompt, encoding="utf-8")

    # Save the URL list for chain mode reference
    if urls:
        chain_file = output_dir / f"{slug}-chain-urls.json"
        existing = []
        if chain_file.exists():
            try:
                existing = json.loads(chain_file.read_text(encoding="utf-8"))
            except:
                existing = []
        existing.extend(urls)
        chain_file.write_text(json.dumps(existing, indent=2), encoding="utf-8")

    return saved


# ── Main ────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Product Demo Generator v3.1 — Doubao Seedream")

    # API Key management commands
    parser.add_argument("--check-key", action="store_true", help="Check if API key is configured")
    parser.add_argument("--save-key", metavar="KEY", help="Save API key to config file")
    parser.add_argument("--validate-key", action="store_true", help="Validate API key works")

    # Generation arguments
    parser.add_argument("--product", help="Product name or description")
    parser.add_argument("--style", default="minimal",
                        choices=["luxury", "minimal", "tech", "natural"],
                        help="Visual style preset")
    parser.add_argument("--shot", default="hero",
                        choices=["hero", "detail", "lifestyle", "reference"],
                        help="Shot type")
    parser.add_argument("--count", type=int, default=1, help="Number of images to generate")
    parser.add_argument("--pif", default=None, help="Product Identity Fingerprint text")
    parser.add_argument("--image", default=None,
                        help="Reference image(s): URL(s) or local path(s), comma-separated")
    parser.add_argument("--chain", action="store_true",
                        help="Consistency chain mode: use previous render as reference")
    parser.add_argument("--save", action="store_true", help="Save prompt alongside image")
    args = parser.parse_args()

    # ── API Key management commands ──
    if args.check_key:
        if check_key():
            print("✅ API key is configured.")
        else:
            print("❌ API key is NOT configured. Run: python generate.py --save-key YOUR_KEY")
        return

    if args.save_key:
        save_key(args.save_key)
        return

    if args.validate_key:
        validate_key()
        return

    # ── Generation requires product name ──
    if not args.product:
        print("ERROR: --product is required for image generation.", file=sys.stderr)
        print("Run --check-key, --save-key, or --validate-key for API key management.", file=sys.stderr)
        sys.exit(1)

    config = load_config()

    # Check API key before generation
    if not config.get("api_key"):
        print("ERROR: VOLCANO_API_KEY not set. Run: python generate.py --save-key YOUR_KEY", file=sys.stderr)
        sys.exit(1)

    # Resolve reference images
    resolved_image = None
    has_reference = False
    if args.image:
        resolved_image = resolve_image_input(args.image)
        has_reference = resolved_image is not None

    # Determine generation mode
    if args.chain:
        mode_label = "一致性链路 (Consistency Chain)"
    elif has_reference:
        mode_label = "图生图 (Image-to-Image)"
    else:
        mode_label = "文生图 (Text-to-Image)"

    print(f"Product: {args.product}")
    print(f"Style: {args.style} | Shot: {args.shot} | Count: {args.count}")
    print(f"Mode: {mode_label}")
    print("=" * 50)

    for i in range(args.count):
        prompt = build_prompt(
            product=args.product,
            style=args.style,
            shot=args.shot,
            pif=args.pif,
            has_reference=has_reference,
            is_chain=args.chain,
        )
        print(f"\n--- Prompt {i+1} ---")
        print(prompt[:500] + "..." if len(prompt) > 500 else prompt)

        result = generate_image(prompt, config, image=resolved_image, is_chain=args.chain)
        if result:
            saved = save_result(result, config, args.product, args.shot, i + 1, prompt)
            print(f"Generated {len(saved)} image(s)")
            for path in saved:
                print(f"  → {path}")
        else:
            print("Generation failed.")
            sys.exit(1)


if __name__ == "__main__":
    main()
