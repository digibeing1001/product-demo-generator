# Hero Shot Prompt Template

The default/first render. Shows the product at its best angle.

## Template

```
Product photography hero shot, [PRODUCT_NAME] as the central subject,
front 3/4 angle (45 degrees from front-left), placed on a clean [SURFACE],
[PIF_PHYSICAL_DESCRIPTION],
[MATERIAL_DESCRIPTION] with [FINISH] finish,
[SCREEN_DETAILS],
[CONTROLS_AND_DETAILS],
[LIGHTING_SETUP],
[BACKGROUND],
[MOOD],
ultra-detailed, photorealistic, 8K resolution, professional product photography,
sharp focus, accurate proportions, studio lighting, octane render, clean composition,
--negative: deformed, blurry, low quality, distorted proportions, extra elements,
floating parts, unrealistic physics, watermark, text error, logo distortion,
changed material, wrong color, inconsistent design
```

## Placeholders

| Placeholder | Source |
|-------------|--------|
| `PRODUCT_NAME` | User-provided name |
| `PIF_PHYSICAL_DESCRIPTION` | Verbatim from Product Identity Fingerprint |
| `MATERIAL_DESCRIPTION` | Verbatim from PIF |
| `FINISH` | Verbatim from PIF |
| `SCREEN_DETAILS` | Verbatim from PIF |
| `CONTROLS_AND_DETAILS` | Verbatim from PIF |
| `LIGHTING_SETUP` | From style preset or user override |
| `BACKGROUND` | From style preset or user override |
| `MOOD` | From style preset or user override |
| `SURFACE` | Default: "white matte surface" or context-appropriate |

## Example Output

```
Product photography hero shot, NovaWatch X1 as the central subject,
front 3/4 angle (45 degrees from front-left), placed on a clean white matte surface,
square-faced smartwatch with rounded corners, approximately 44mm case,
brushed aluminum silver body with matte black ceramic bezel,
1.8-inch rectangular OLED display, thin bezels, always-on watch face showing analog time,
digital crown on the right side + one flat button below it,
soft diffused studio lighting with subtle rim light from top-right,
pure white seamless background,
clean, Scandinavian, Apple-style aesthetic,
ultra-detailed, photorealistic, 8K resolution, professional product photography,
sharp focus, accurate proportions, studio lighting, octane render, clean composition
```
