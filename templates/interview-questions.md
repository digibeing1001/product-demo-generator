# Product Interview Script v3.1

Complete structured interview for gathering product information before image generation.
Supports reference image workflows and consistency chain mode.

## Pre-Phase: API Key Check

Before starting any interview, verify the user has configured their API key.

**If API key not configured**, ask:

> ⚙️ 首次使用需要配置生图 API Key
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

**After user provides key**, save it and validate:
```bash
python scripts/generate.py --save-key "user-provided-key"
python scripts/generate.py --validate-key
```

## Phase 0: Reference Image Check

**Ask FIRST**:

> 你有参考图吗？比如草图、设计稿、竞品照片、灵感图？可以直接发图片给我。

**Decision**:
- **User provides images** → 图生图模式. Skip questions answered by the reference.
- **No images** → 文生图模式. Continue to full interview.

If reference images provided:
1. Describe what you see in each image back to the user
2. Extract key visual features as defaults
3. Ask clarifying questions:
   - 这几张图分别提供了什么参考？外形？材质？风格？
   - 哪些方面要忠于参考图？哪些方面可以自由发挥？
   - 参考图中有哪些你**不想**保留的元素？

## Phase 1: Product Interview

### Product Identity
1. **Name**: What is the product's name or working title?
2. **Category**: What type of product is this?
3. **Function**: What is the primary purpose? What problem does it solve?

### Physical Form
4. **Shape**: Describe the overall shape.
5. **Size**: How big is it? Use a familiar reference.
6. **Structure**: Any distinctive structural features?

### Materials & Colors
7. **Body Material**: What is the main outer material?
8. **Color Scheme**: What are the main colors?
9. **Surface Finish**: How does the surface look?

### Details & Branding
10. **Screen/Display**: Does it have a screen? Describe it.
11. **Controls**: Buttons, dials, switches, touch areas?
12. **Logo/Branding**: Any logo or brand name?
13. **Indicators**: LEDs, status lights, labels, icons?

### Scene & Style
14. **Background**: What kind of background?
15. **Lighting**: Any lighting preference?
16. **Angle**: Preferred camera angle?
17. **Mood/Vibe**: What feeling should the image convey?

### Output Plan
18. **Renders**: How many images? What views/scenes?
19. **Consistency**: Any elements that MUST stay identical?
20. **Explain chain**: "第一张图确定后，后续每张图都会以前一张图为参考生成，确保产品外观一致。"

## Probing Techniques

When answers are vague:
- **Material**: "Is it more like an iPhone's aluminum or a Samsung phone's glass back?"
- **Color**: "Would you call it more of a warm silver or cool silver?"
- **Size**: "If you held it in one hand, would your fingers wrap around it?"
- **Shape**: "Is the overall silhouette closer to a square, circle, or something else?"
- **Lighting**: "Apple product photo or dramatic car advertisement?"
- **Reference**: "Keep the exact shape and just change material, or is the vibe more important?"

## Recording Answers

Compile into **Product Identity Fingerprint**:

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
Reference Images: [URLs/paths, or "none - text-to-image mode"]
Generation Mode: [文生图 / 图生图]
```

Read PIF back to user for confirmation before generating.
