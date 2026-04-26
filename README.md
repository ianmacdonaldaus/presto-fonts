# Presto Font Testing Suite

Test which Google Fonts render reliably on the Pimoroni Presto without crashing. Includes 16 converted heavy/black weight fonts and Material Symbols icons for UI development.

## Quick Start

1. **Copy fonts to Presto**:
   ```bash
   mpremote connect /dev/cu.usbmodem2101 cp af/*.af :/
   mpremote connect /dev/cu.usbmodem2101 cp font_test.py :font_test.py
   ```

2. **Run the test**:
   ```bash
   mpremote connect /dev/cu.usbmodem2101 run font_test.py
   ```

   The script renders each font at 3 sizes (80px, 52px, 32px), displays for 5 seconds, and catches any crashes. Results shown on final summary screen.

## Fonts Included

### Heavy Text Fonts (11)
- **Anton** — ultra-condensed heavy
- **BebasNeue** — condensed geometric
- **BlackHanSans** — Korean-style heavy
- **Exo2** — geometric heavy
- **FjallaOne** — compressed heavy
- **Montserrat** — geometric black
- **Nunito** — rounded black (largest, 20KB)
- **Oswald** — condensed bold
- **Poppins** — geometric black
- **Righteous** — art-deco heavy
- **Roboto** — standard black weight

### Modern Geometric Blacks (5)
- **Geist** — clean minimalist
- **Inter** — popular UI font (largest text, 21KB)
- **DM Sans** — geometric grotesque
- **Outfit** — contemporary sans
- **Plus Jakarta Sans** — extra bold variant

### Icon Fonts
- **Material Symbols Outlined** — minimal icon style (2,500+ icons)
- **Material Symbols Rounded** — soft icon style

## Documentation

- **[CLAUDE.md](CLAUDE.md)** — Project setup, conversion workflow, key findings
- **[ICONS.md](ICONS.md)** — Material Symbols icon codepoints and usage examples

## Key Finding: 16-Bit Afinate Requirement

Fonts **must** be converted with the **16-bit afinate branch** (Gadgetoid fork) to avoid crashes:

```bash
# CORRECT: Use Gadgetoid 16-bit branch
git clone --branch feature/16bit-afinate https://github.com/Gadgetoid/alright-fonts

# WRONG: Stock alright-fonts produces 8-bit contours that crash Presto
git clone https://github.com/lowfatcode/alright-fonts
```

Stock `afinate` produces incompatible .af files that crash immediately on `set_font()`. The 16-bit branch ensures proper contour encoding for PicoVector.

## Conversion Workflow

```bash
# 1. Get font URL from Google Fonts CSS API
curl -sA "Mozilla/5.0" "https://fonts.googleapis.com/css2?family=FontName:wght@900&display=swap" | grep -oE 'https://fonts.gstatic.com[^)]+'

# 2. Download TTF
curl -sL "URL" -o FontName.ttf

# 3. Convert with 16-bit afinate
PYTHONPATH=/tmp/alright-fonts-16bit /tmp/alright-fonts-16bit/afinate \
  --font FontName.ttf \
  --quality medium \
  --characters "ASCII charset" \
  FontName.af

# 4. Copy to Presto
mpremote connect /dev/cu.usbmodem2101 cp FontName.af :FontName.af
```

## Using Icons in Your App

See [ICONS.md](ICONS.md) for Material Symbols codepoints:

```python
ICONS = {
    'home': chr(0xE88A),
    'volume_up': chr(0xE050),
    'cloud': chr(0xE2BD),
    # ... 15 more defined
}

vector.set_font('Roboto-Medium-With-Material-Symbols.af', 48)
vector.text(ICONS['home'], 100, 100)  # renders home icon
```

All Material Symbols documented at: https://fonts.google.com/icons

## File Sizes

| Font | Size | Notes |
|------|------|-------|
| BebasNeue | 4.8KB | smallest, simplest geometry |
| Poppins | 5.0KB | clean geometric |
| Inter | 21KB | largest, most complex |
| Nunito | 20KB | rounded style, complex |
| Material Symbols | 7.0KB | both variants |

## Testing Status

Run `font_test.py` on your Presto to identify which fonts work reliably. The script will:
- Display each font with sample text
- Show memory used per font
- Catch crashes and log FAIL
- Provide summary of OK/FAIL results

Expected: Most modern geometric fonts (Geist, Inter, DM Sans, Outfit, Poppins, Roboto) should pass. Complex fonts (Nunito, Anton) may crash.

## License

Fonts sourced from Google Fonts (Apache 2.0). See individual font licenses on https://fonts.google.com/

## Related

- [Pimoroni Presto](https://github.com/pimoroni/presto)
- [PicoVector Fonts](https://github.com/pimoroni/picovector-fonts)
- [Alright Fonts (16-bit fork)](https://github.com/Gadgetoid/alright-fonts/tree/feature/16bit-afinate)
