# Presto Fonts & Icons Guide

## Project Goal

Test which Google Fonts (heavy/black weights) render reliably on the Pimoroni Presto without crashing. Use fonts converted with the **16-bit afinate branch** (Gadgetoid fork) for PicoVector compatibility.

## Key Findings

- **Use 16-bit afinate branch**: Stock `alright-fonts` produces incompatible 8-bit contours that crash the Presto
- **Correct tool**: https://github.com/Gadgetoid/alright-fonts/tree/feature/16bit-afinate
- **Conversion command**: `afinate --font font.ttf --quality medium --characters "CHARS" output.af`
- **Memory**: Larger fonts (20KB+ .af files) need ANTIALIAS_BEST disabled or ANTIALIAS_FAST used instead

## Font Testing

Run `font_test.py` on the Presto to test all 16 fonts. Script:
- Renders each font at 3 sizes (80px, 52px, 32px)
- Displays for 5 seconds
- Catches crashes and logs FAIL
- Shows memory usage per font
- Ends with summary screen (OK/FAIL)

## Icons for Your App

Use Material Symbols icons via `Roboto-Medium-With-Material-Symbols.af` (already on Presto).

See [ICONS.md](ICONS.md) for codepoint mappings and usage examples.

## Font Conversion Workflow

If adding new fonts:

```bash
# 1. Get font URL from Google Fonts CSS API
curl -sA "Mozilla/5.0" "https://fonts.googleapis.com/css2?family=FontName:wght@900&display=swap" | grep -oE 'https://fonts.gstatic.com[^)]+'

# 2. Download TTF
curl -sL "URL" -o FontName.ttf

# 3. Convert with 16-bit afinate
PYTHONPATH=/tmp/alright-fonts-16bit /tmp/alright-fonts-16bit/afinate \
  --font FontName.ttf \
  --quality medium \
  --characters "printable ASCII + icons" \
  FontName.af

# 4. Copy to Presto
mpremote connect /dev/cu.usbmodem2101 cp FontName.af :FontName.af
```

## Presto Connection

Serial port: `/dev/cu.usbmodem2101`

Common mpremote commands:
- `mpremote connect /dev/cu.usbmodem2101 ls` — list files
- `mpremote connect /dev/cu.usbmodem2101 run script.py` — run a script
- `mpremote connect /dev/cu.usbmodem2101 cp file.af :file.af` — copy to Presto
