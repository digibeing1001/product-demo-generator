---
name: product-demo-generator
description: |
  AI product rendering generator using Doubao Seedream image models (Volcano Engine).
  v3.1: Supports text-to-image, image-to-image (reference), and consistency chain mode.
  First-time setup requires user to provide VOLCANO_API_KEY.
version: 3.1.0
author: digibeing1001
license: MIT
metadata:
  hermes:
    tags: [product-design, image-generation, doubao, seedream, rendering, ai-art, reference-image, consistency]
    related_skills: []
---

# Product Demo Generator v3.1

Generate high-quality product demo/render images using Doubao Seedream image models (via Volcano Engine Ark API).

**核心逻辑**：
- **文生图** — 用户只用文字描述产品 → 调 Seedream API 生成
- **图生图** — 用户上传了参考图 → 用参考图 + prompt 调 Seedream API
- **一致性链路** — 第一张图确定后，后续所有图都以前一张图为参考生成，确保产品外观一致

## When to Use

Trigger when the user wants to:
- Create product renders, demo images, or concept visualizations
- Generate marketing/presentation images for a product idea
- Produce multiple consistent views of the same product
- Visualize a product before physical prototyping
- Use reference images (sketches, photos, competitor products) to guide generation

## Phase 0: First-Time Setup (API Key)

**CRITICAL**: Before ANY image generation, check if `VOLCANO_API_KEY` is configured.

### How to Check

Run the generate.py script with `--check-key` flag, or check environment variable directly:

```bash
python scripts/generate.py --check-key
```

If the key is NOT set, you MUST ask the user:

> ⚙️ **首次使用需要配置生图 API Key**
>
> 本 skill 使用豆包 Seedream 大模型生成产品渲染图，需要火山引擎的 API Key。
>
> **获取步骤**：
> 1. 注册 [火山引擎](https://www.volcengine.com/) 账号
> 2. 进入 [火山方舟控制台](https://console.volcengine.com/ark)
> 3. 创建 API Key（左侧菜单 → API Key 管理）
> 4. 开通 Seedream 模型权限（模型广场 → Doubao-Seedream-5.0-lite → 开通）
>
> 请提供你的 API Key，我会帮你配置好。

### How to Save the Key

Once the user provides the key, save it to the config file:

```bash
# Write the key to config
python scripts/generate.py --save-key "your-api-key-here"
```

Or set it as environment variable:

```bash
export VOLCANO_API_KEY="your-api-key-here"
```

**Key Storage**:
- The key is saved in `templates/config.yaml` (local to this skill only)
- Alternatively stored as environment variable `VOLCANO_API_KEY`
- Never share or expose the key in conversation

### Key Validation

After the key is saved, validate it works:

```bash
python scripts/generate.py --validate-key
```

## Phase 1: Reference Image Check

Before the formal interview, check if the user has reference images.

> 你有参考图吗？比如草图、设计稿、竞品照片、灵感图？可以直接发图片给我。

**Decision Tree**:
- **User uploaded images** → This is 图生图 (Image-to-Image). Skip to Phase 2, then use `image` parameter in API.
- **User has no images** → This is 文生图 (Text-to-Image). Continue to full interview in Phase 2.

If the user provides reference images:
1. Describe what you see in each image back to the user for confirmation
2. Extract key visual features (shape, material, color, style) as defaults
3. Skip interview questions clearly answered by the reference
4. Store the image URL/path for use as `image` parameter in Seedream API

## Phase 2: Product Interview

Before generating ANY image, you MUST interview the user. Do NOT guess product details.

**Product Identity**
1. Product name / working title?
2. Product category? (e.g., consumer electronics, furniture, wearable, appliance)
3. Primary function / what problem it solves?

**Physical Form**
4. Overall shape? (e.g., rounded rectangle, cylinder, organic, geometric angular)
5. Approximate dimensions? (e.g., palm-sized, desk-sized, hand-held)
6. Key structural features? (e.g., single screen + button, foldable, modular)

**Materials & Colors**
7. Outer shell / body material? (e.g., brushed aluminum, matte plastic, glass, fabric)
8. Color scheme? (primary + accent colors, or "you decide")
9. Surface finish? (glossy, matte, textured, transparent, metallic)

**Details & Branding**
10. Screen/display? (size relative to body, shape, bezel style, always-on vs bright)
11. Buttons/ports/controls? (location, style, quantity)
12. Logo or branding elements? (position, style, or "no logo")
13. Any text/indicators on the product? (LEDs, labels, icons)

**Scene & Style**
14. Background style? (pure white studio, gradient, environment/lifestyle, transparent)
15. Lighting preference? (soft studio, dramatic, natural daylight, neon)
16. Camera angle? (front 45° hero, top-down, side profile, exploded view)
17. Mood/vibe? (premium luxury, friendly consumer, industrial professional, futuristic)

**Consistency & Output**
18. How many renders do you need? What views/scenes?
19. Any specific elements that MUST stay identical across all renders?

## Phase 3: Build Product Identity Fingerprint (PIF)

After the interview, construct a locked PIF — used verbatim in ALL render prompts.

```
PRODUCT IDENTITY FINGERPRINT
============================
Name: [product name]
Category: [category]
Shape: [shape description]
Dimensions: [size reference]
Material: [material + finish]
Colors: [primary] body + [accent] highlights
Screen: [screen description]
Controls: [buttons/ports description]
Branding: [logo position and style]
Details: [LEDs, text, indicators]
Reference Images: [list URLs/paths, or "none - text-to-image mode"]
```

**RULE**: Every render prompt must include the FULL PIF. Do not summarize or paraphrase — copy it verbatim.

Read the PIF back to the user for confirmation before generating.

## Phase 4: Image Generation

### Generation Modes

The skill has 3 generation modes:

| Mode | Trigger | API Parameters |
|------|---------|---------------|
| **文生图** (Text-to-Image) | No reference images from user | `prompt` only |
| **图生图** (Image-to-Image) | User uploaded reference images | `prompt` + `image` |
| **一致性链路** (Consistency Chain) | 2nd+ render of same product | `prompt` + `image` (using previous output URL) |

### Generation Flow

```
Step 1: User provides text description ONLY
  → 文生图 (text-to-image)
  → Generate first image with prompt + PIF
  → Save the output image URL

Step 2: User approves first image OR requests next angle/scene
  → 一致性链路 (consistency chain)
  → Use the APPROVED first image as `image` parameter
  → Generate next image with same PIF + new scene description
  → Save this output URL for next chain link

Step 3: Repeat Step 2 for each additional render
  → Each new render uses the PREVIOUS render as reference
  → PIF stays locked across the entire chain
```

**With Reference Images**:

```
Step 1: User provides reference images
  → 图生图 (image-to-image)
  → Generate first image with prompt + PIF + user's reference image(s)
  → Save the output image URL

Step 2: User approves first image OR requests next angle/scene
  → 一致性链路 (consistency chain)
  → Use the APPROVED first image as `image` parameter (NOT the original reference)
  → Generate next image with same PIF + new scene description
  → Save this output URL for next chain link

Step 3: Repeat Step 2 for each additional render
```

### Why Consistency Chain Works

- Each subsequent render references the **previously approved** render
- This creates a visual "DNA" that carries through the entire chain
- Small deviations accumulate slowly, keeping all renders recognizably the same product
- The PIF in the prompt reinforces the product details at every step

### API Call Method

**Primary**: Call `generate.py` script.

```bash
# 文生图 (Text-to-Image) — no reference
python scripts/generate.py \
  --product "Plaud Note Pro" \
  --style "minimal" \
  --shot "hero" \
  --pif "PRODUCT IDENTITY FINGERPRINT..."

# 图生图 (Image-to-Image) — with user's reference
python scripts/generate.py \
  --product "Plaud Note Pro" \
  --style "minimal" \
  --shot "hero" \
  --pif "PRODUCT IDENTITY FINGERPRINT..." \
  --image "https://example.com/sketch.png"

# 一致性链路 (Consistency Chain) — using previous output
python scripts/generate.py \
  --product "Plaud Note Pro" \
  --style "minimal" \
  --shot "detail" \
  --pif "PRODUCT IDENTITY FINGERPRINT..." \
  --image "https://ark-generated-url/previous-render.png" \
  --chain
```

### Seedream Model Selection

| Model ID | Best For | Ref Image | Output |
|----------|----------|-----------|--------|
| `Doubao-Seedream-5.0-lite` | Best quality, web search, up to 10 ref | ✅ | 2K/3K |
| `Doubao-Seedream-4.5` | High quality, 2K/4K | ✅ | 2K/4K |
| `Doubao-Seedream-4.0` | Good quality, fast, 1K-4K | ✅ | 1K-4K |

**Default**: `Doubao-Seedream-5.0-lite`

### Reference Image API Parameters (图生图)

- **Single reference**: `"image": "https://..."`
- **Multiple references**: `"image": ["https://ref1.png", "https://ref2.png"]`
- **Consistency chain**: `"image": "https://previous-output-url.png"` + `"scale": 0.5`

**Constraints**:
- Max 10 images (recommend ≤ 6)
- Supported formats: JPEG, PNG, WebP, BMP, TIFF, GIF (5.0 lite)
- Single image ≤ 10 MB (5.0 lite) or ≤ 15 MB (4.0/4.5)
- Max resolution: 6000×6000 (5.0 lite) or 4096×4096 (4.0/4.5)

### Scale Parameter (图生图 influence control)

| Scale | Effect | When to Use |
|-------|--------|-------------|
| 0.3 | Very faithful to reference | Consistency chain (keep product identical) |
| 0.5 | Balanced (default) | Reference as guide, text refines details |
| 0.7 | Mostly text-driven | Reference for mood only |

**For consistency chain**: use `scale: 0.3-0.4` to keep the product as close to the previous render as possible.

## Phase 5: User Feedback Loop

Present each render with:
- The image
- A brief description of what was rendered
- A numbered list of adjustable aspects:
  1. Material/texture
  2. Color scheme
  3. Lighting
  4. Background/scene
  5. Camera angle
  6. Specific detail accuracy

When user requests changes:
- **Product feature change**: Update PIF → regenerate from scratch (文生图 or new 图生图)
- **Scene/angle change only**: Keep PIF → use consistency chain with previous approved image
- **Approve and continue**: Save this image URL → use as reference for next render

## API Configuration

### Volcano Engine Setup

```bash
export VOLCANO_API_KEY="your-api-key"
export VOLCANO_ENDPOINT="https://ark.cn-beijing.volces.com/api/v3"
```

Getting your API Key:
1. Register at [火山引擎](https://www.volcengine.com/)
2. Go to [火山方舟控制台](https://console.volcengine.com/ark)
3. Create API Key
4. Enable Seedream model access

### Alternative Providers

Edit `templates/config.yaml` to switch:
- OpenAI DALL·E 3
- Any OpenAI-compatible image endpoint

## Files

- `templates/interview-questions.md` — Full interview script
- `templates/prompt-templates/` — Shot-type prompt templates
  - `hero-shot.md` — Hero angle
  - `detail-shot.md` — Close-up detail
  - `lifestyle-shot.md` — In-context lifestyle
  - `reference-shot.md` — Reference-image guided + consistency chain
- `templates/config.yaml` — API and style configuration
- `scripts/generate.py` — Generation script (Seedream API + consistency chain)

## Tips for Best Results

1. **First render is the anchor**: Invest time getting the hero shot right — all subsequent renders chain from it
2. **Consistency chain over re-generation**: Once a render is approved, always use it as reference for the next one
3. **Low scale for consistency**: Use scale 0.3-0.4 in chain mode to prevent product drift
4. **Reference images help**: Even a rough sketch dramatically improves first-render accuracy
5. **Limit chain length**: 3-5 consistent renders per chain; longer chains may accumulate drift
6. **PIF is sacred**: Never paraphrase or summarize the PIF between renders

## Changelog

### v3.1.0
- Added first-time API Key setup flow (Phase 0)
- Added consistency chain mode — auto-use previous render as reference for next
- Clarified text-to-image vs image-to-image vs consistency chain modes
- Added `--chain` flag to generate.py for consistency chain mode
- Added `--check-key`, `--validate-key`, `--save-key` commands
- Adjusted default scale for chain mode (0.3-0.4)

### v3.0.0
- Added reference image support
- Switched to Doubao Seedream as primary API
- Added Seedream 5.0 lite / 4.5 / 4.0 model options
