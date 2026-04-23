# Reference-Guided & Consistency Chain Shot Templates v3.1

## Shot Types Overview

| Mode | Template | When to Use |
|------|----------|-------------|
| 文生图 (hero/detail/lifestyle) | Standard templates | No reference images, text description only |
| 图生图 (reference) | Reference template below | User uploaded reference images |
| 一致性链路 (chain) | Chain template below | 2nd+ render, using previous output as reference |

---

## 图生图 (Image-to-Image) Templates

### Single Reference (Sketch → 3D Render)

```
Product photography rendering, [product name] matching the overall form factor and layout shown in the reference image,
transform the sketch-like appearance into a photorealistic 3D product render,
[PIF Physical Description],
[Material & Color], [Screen/Display Details], [Controls & Details],
soft studio lighting with subtle rim light, [background style],
clean composition, ultra-detailed, photorealistic, 8K resolution,
professional product photography, sharp focus, accurate proportions,
octane render, studio lighting.
Negative: deformed, blurry, low quality, distorted proportions, extra elements,
floating parts, unrealistic physics, watermark, text error, logo distortion,
changed material, wrong color, inconsistent design, cartoon, illustration,
sketch lines, flat shading, 2D appearance
```

### Single Reference (Photo → Modified Product)

```
Product photography rendering, [product name] based on the reference product shown,
[same/different] form factor with the following modifications: [list changes],
[PIF Physical Description],
[Material & Color], [Screen/Display Details], [Controls & Details],
[lighting setup], [camera angle], [background style],
[mood/vibe], ultra-detailed, photorealistic, 8K resolution,
professional product photography, sharp focus, accurate proportions,
octane render, clean composition.
Negative: deformed, blurry, low quality, distorted proportions, extra elements,
floating parts, unrealistic physics, watermark, text error, logo distortion,
changed material, wrong color, inconsistent design
```

### Multiple References (Feature Fusion)

```
Product photography rendering, [product name] combining features from the reference images,
take the [feature A] from the first reference and [feature B] from the second reference,
[PIF Physical Description],
[Material & Color], [Screen/Display Details], [Controls & Details],
[lighting setup], [camera angle], [background style],
[mood/vibe], ultra-detailed, photorealistic, 8K resolution,
professional product photography, sharp focus, accurate proportions,
octane render, clean composition.
Negative: deformed, blurry, low quality, distorted proportions, extra elements,
floating parts, unrealistic physics, watermark, text error, logo distortion,
changed material, wrong color, inconsistent design
```

---

## 一致性链路 (Consistency Chain) Templates

**Core Principle**: The reference image IS the previous render. Only change the camera angle and scene — the product itself stays identical.

### Chain: Hero → Detail Shot

```
Product photography, [product name] identical to the reference image,
same product with exact same materials, colors, shape and proportions,
only the camera angle and scene have changed,
macro product detail shot, extreme close-up of [specific feature],
shallow depth of field, highlighting material texture,
[PIF Physical Description],
ultra-detailed, photorealistic, 8K resolution, professional product photography,
sharp focus, accurate proportions, studio lighting, octane render, clean composition.
Negative: deformed, blurry, low quality, distorted proportions, extra elements,
floating parts, unrealistic physics, watermark, text error, logo distortion,
changed material, wrong color, inconsistent design, different product,
changed shape, wrong proportions, color shift, material change, product drift
```

### Chain: Hero → Lifestyle Shot

```
Product photography, [product name] identical to the reference image,
same product with exact same materials, colors, shape and proportions,
only the camera angle and scene have changed,
lifestyle product photography, [product name] in a realistic usage context,
[scene description], natural lighting, realistic environment,
photorealistic, 8K resolution, editorial photography style,
accurate scale, natural shadows.
[PIF Physical Description].
Negative: deformed, blurry, low quality, distorted proportions, extra elements,
floating parts, unrealistic physics, watermark, text error, logo distortion,
changed material, wrong color, inconsistent design, different product,
changed shape, wrong proportions, color shift, material change, product drift
```

### Chain: Hero → Different Angle

```
Product photography, [product name] identical to the reference image,
same product with exact same materials, colors, shape and proportions,
only the camera angle has changed to [new angle description],
[PIF Physical Description],
ultra-detailed, photorealistic, 8K resolution, professional product photography,
sharp focus, accurate proportions, studio lighting, octane render, clean composition.
Negative: deformed, blurry, low quality, distorted proportions, extra elements,
floating parts, unrealistic physics, watermark, text error, logo distortion,
changed material, wrong color, inconsistent design, different product,
changed shape, wrong proportions, color shift, material change, product drift
```

---

## Scale Parameter Guide

| Scale | Effect | When to Use |
|-------|--------|-------------|
| 0.3 | Very faithful to reference | **一致性链路** (keep product identical) |
| 0.35 | Faithful with slight flexibility | **一致性链路** (default chain setting) |
| 0.5 | Balanced | 图生图 with user reference (default) |
| 0.7 | Mostly text-driven | Reference for mood/style only |

## Chain Best Practices

1. **Always use low scale (0.3-0.4)** in chain mode to prevent product drift
2. **Add chain-specific negatives**: "different product, changed shape, wrong proportions, color shift, material change, product drift"
3. **Explicitly state "identical to the reference image"** in the prompt
4. **Only describe what changes** (angle, scene) — don't re-describe the product in new terms
5. **Max 5 renders per chain** — longer chains accumulate drift; start a fresh chain if needed
6. **If product needs changes**: break the chain, update PIF, start a new 文生图 or 图生图 from scratch
