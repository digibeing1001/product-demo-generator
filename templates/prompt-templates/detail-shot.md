# Detail Shot Prompt Template

Close-up or macro shot highlighting a specific feature, material, or detail of the product.

## Template

```
Macro product detail shot, extreme close-up of [FOCUS_AREA] on [PRODUCT_NAME],
[PIF_PHYSICAL_DESCRIPTION],
highlighting [MATERIAL] texture and [FINISH] finish,
shallow depth of field, sharp focus on [FOCUS_AREA],
[SCREEN_DETAILS if relevant],
[CONTROLS_AND_DETAILS],
[LIGHTING_SETUP],
[BACKGROUND],
[MOOD],
ultra-detailed, photorealistic, 8K resolution, macro product photography,
studio lighting, material texture emphasis, octane render,
--negative: deformed, blurry, low quality, distorted proportions, extra elements,
floating parts, unrealistic physics, watermark, text error, logo distortion,
changed material, wrong color, inconsistent design
```

## Placeholders

| Placeholder | Source |
|-------------|--------|
| `FOCUS_AREA` | User-specified: e.g., "the digital crown", "screen bezel", "back panel", "charging port", "logo engraving" |
| `PRODUCT_NAME` | User-provided name |
| `PIF_PHYSICAL_DESCRIPTION` | Verbatim from Product Identity Fingerprint |
| `MATERIAL` | Verbatim from PIF |
| `FINISH` | Verbatim from PIF |
| `SCREEN_DETAILS` | Verbatim from PIF (include only if relevant to focus area) |
| `CONTROLS_AND_DETAILS` | Verbatim from PIF |
| `LIGHTING_SETUP` | Usually more dramatic/raking light to emphasize texture |
| `BACKGROUND` | Blurred/dark to isolate the detail |
| `MOOD` | From style preset or user override |

## Example Output

```
Macro product detail shot, extreme close-up of the digital crown on NovaWatch X1,
square-faced smartwatch with rounded corners, approximately 44mm case,
brushed aluminum silver body with matte black ceramic bezel,
highlighting brushed aluminum texture and matte finish,
shallow depth of field, sharp focus on the digital crown,
digital crown on the right side + one flat button below it,
dramatic side lighting with strong shadows to emphasize texture,
dark blurred background,
clean, Scandinavian, Apple-style aesthetic,
ultra-detailed, photorealistic, 8K resolution, macro product photography,
studio lighting, material texture emphasis, octane render
```
