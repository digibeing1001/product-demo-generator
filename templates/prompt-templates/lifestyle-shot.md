# Lifestyle Shot Prompt Template

Product in a real-world context, showing scale and use case.

## Template

```
Lifestyle product photography, [PRODUCT_NAME] in [USAGE_CONTEXT],
[PIF_PHYSICAL_DESCRIPTION],
[MATERIAL_DESCRIPTION] with [FINISH] finish,
[SCREEN_DETAILS],
[CONTROLS_AND_DETAILS],
[USER_INTERACTION] (optional),
[ENVIRONMENT_DESCRIPTION],
[NATURAL_LIGHTING],
[MOOD],
photorealistic, 8K resolution, editorial photography style,
realistic environment, accurate scale, natural shadows,
--negative: deformed, blurry, low quality, distorted proportions, extra elements,
floating parts, unrealistic physics, watermark, text error, logo distortion,
changed material, wrong color, inconsistent design
```

## Placeholders

| Placeholder | Source |
|-------------|--------|
| `USAGE_CONTEXT` | User-specified scenario: e.g., "on a designer's desk", "on a runner's wrist during morning jog", "on a marble bathroom counter" |
| `PRODUCT_NAME` | User-provided name |
| `PIF_PHYSICAL_DESCRIPTION` | Verbatim from Product Identity Fingerprint |
| `MATERIAL_DESCRIPTION` | Verbatim from PIF |
| `FINISH` | Verbatim from PIF |
| `SCREEN_DETAILS` | Verbatim from PIF |
| `CONTROLS_AND_DETAILS` | Verbatim from PIF |
| `USER_INTERACTION` | Optional: "human hand reaching toward", "person wearing", "finger touching screen" |
| `ENVIRONMENT_DESCRIPTION` | Detailed scene description matching usage context |
| `NATURAL_LIGHTING` | Context-appropriate: "morning sunlight through window", "warm indoor lighting", "outdoor daylight" |
| `MOOD` | From style preset or user override |

## Example Output

```
Lifestyle product photography, NovaWatch X1 on a designer's minimalist desk,
square-faced smartwatch with rounded corners, approximately 44mm case,
brushed aluminum silver body with matte black ceramic bezel,
1.8-inch rectangular OLED display showing analog watch face,
digital crown on the right side + one flat button below it,
human hand casually resting nearby (not touching),
clean white desk with a potted succulent and soft morning light,
natural daylight from left window with soft shadows,
clean, Scandinavian, Apple-style aesthetic,
photorealistic, 8K resolution, editorial photography style,
realistic environment, accurate scale, natural shadows
```

## Scale Anchor Rule

In lifestyle shots, ALWAYS include a scale reference:
- Human hand/arm
- Common object (coffee cup, phone, keyboard, book)
- Furniture element (desk edge, chair arm)

This prevents the AI from rendering the product at incorrect sizes.
