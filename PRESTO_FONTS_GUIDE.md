# Presto Font Handling Guide

**Use this document to brief Claude on proper font handling for any Presto app.** Save this in your project and reference it when working with fonts.

## The Problem: Font Crashes on Presto

Presto apps using custom fonts often crash with no error message. The font loads, PicoVector initializes, but `set_font()` causes an immediate hard crash (device freezes, REPL dies, need to reboot).

**Root cause**: Most font conversion tools produce incompatible .af files for the Presto's PicoVector renderer.

## The Solution: Use 16-Bit Afinate

**Requirement**: Convert fonts using the **16-bit afinate branch** (Gadgetoid fork), not the stock alright-fonts tool.

```bash
# CORRECT — Use Gadgetoid's 16-bit branch
git clone --branch feature/16bit-afinate https://github.com/Gadgetoid/alright-fonts

# WRONG — Stock tool produces 8-bit contours that crash Presto
git clone https://github.com/lowfatcode/alright-fonts
```

The 16-bit branch ensures proper contour encoding for PicoVector's 16-bit format. Stock afinate produces 8-bit contours that cause memory corruption on load.

## Font Conversion Workflow

### 1. Get the Font URL

```bash
# Query Google Fonts CSS API to find the actual TTF download URL
curl -sA "Mozilla/5.0" "https://fonts.googleapis.com/css2?family=FontName:wght@900&display=swap" | grep -oE 'https://fonts.gstatic.com[^)]+'
```

Example output: `https://fonts.gstatic.com/s/roboto/v51/KFOMCnqEu92Fr1ME7kSn66aGLdTylUAMQXC89YmC2DPNWuZtammT.ttf`

### 2. Download the TTF

```bash
curl -sL "URL" -o FontName.ttf
```

### 3. Convert with 16-Bit Afinate

```bash
# Install fonttools dependency
pip3 install fonttools simplification

# Set up 16-bit afinate
git clone --branch feature/16bit-afinate https://github.com/Gadgetoid/alright-fonts /tmp/alright-fonts-16bit

# Convert the font
PYTHONPATH=/tmp/alright-fonts-16bit /tmp/alright-fonts-16bit/afinate \
  --font FontName.ttf \
  --quality medium \
  --characters "printable ASCII" \
  FontName.af
```

**Quality levels**:
- `low` — smallest file, slightly rougher curves (safe for memory-constrained use)
- `medium` — balanced quality/size (recommended)
- `high` — highest quality, largest file (risk on Presto)

### 4. Test on Presto

Copy to device and test immediately:

```bash
mpremote connect /dev/cu.usbmodem2101 cp FontName.af :FontName.af
mpremote connect /dev/cu.usbmodem2101 exec "
from picovector import PicoVector
from presto import Presto
p = Presto()
v = PicoVector(p.display)
v.set_font('FontName.af', 24)
v.text('TEST', 100, 100)
p.update()
"
```

If this renders, the font is good. If the device freezes/reboots, the font is incompatible.

## Common Font Issues & Fixes

### Issue: "set_font() hangs/crashes immediately"

**Cause**: Font was converted with stock afinate (8-bit), not 16-bit branch.

**Fix**: Reconvert using `/tmp/alright-fonts-16bit/afinate` (Gadgetoid fork).

### Issue: "Font renders but app crashes later, during drawing"

**Cause**: Insufficient memory (RAM exhausted by ANTIALIAS_BEST + large font + complex scene).

**Fixes**:
```python
# Option 1: Use ANTIALIAS_NONE (fastest, smallest memory)
vector.set_antialiasing(ANTIALIAS_NONE)

# Option 2: Convert font with --quality low (smaller contours)
afinate --quality low ...

# Option 3: Reduce font size or avoid rendering many glyphs at once
vector.set_font('font.af', 24)  # smaller size = less memory
```

### Issue: "Only some fonts work, others crash"

**Cause**: Complex fonts (many contour points, CJK characters) exhaust memory or expose edge cases.

**Fixes**:
- Test with `--quality low` for complex fonts
- Use subset of characters if available: `--characters "ABC123"`
- Consider switching to simpler fonts (geometric sans-serifs work best)

### Issue: "Font works at size 24px but crashes at 48px"

**Cause**: Larger font sizes require more memory for rendering. PicoVector allocates buffers per glyph.

**Fix**: Use `ANTIALIAS_NONE` or reduce character set:
```python
vector.set_antialiasing(ANTIALIAS_NONE)
vector.set_font('complex-font.af', 48)
```

## Recommended Fonts

These fonts convert reliably with 16-bit afinate and work well on Presto:

**Safe choice** (modern geometric sans-serifs, tested):
- Roboto (Black weight)
- Poppins (Black weight)
- Inter (weight 900)
- Montserrat (Black weight)
- Geist (Black weight)
- DM Sans (Black weight)

**Avoid** (complex contours, high crash risk):
- Fonts with many curves (handwriting, script fonts)
- CJK fonts (very large character sets)
- Decorative fonts with intricate details
- Font families with high feature complexity

## Memory Considerations

Presto has ~256KB RAM. A typical app stack:
- OS/runtime: ~50KB
- PicoVector rendering buffer: ~50-100KB
- App code/data: ~20-50KB
- **Available for fonts**: ~50-100KB

**File size is not the limiting factor**. The .af format is compact, but rendering large glyphs at large sizes consumes temporary RAM buffers during draw operations.

**Estimate memory usage**:
```python
import gc
mem_before = gc.mem_free()
vector.set_font('font.af', 72)
vector.text('Text', x, y)
mem_after = gc.mem_free()
print(f"Rendering used {mem_before - mem_after} bytes")
```

Large font sizes + ANTIALIAS_BEST can easily use 50KB per glyph. Use `ANTIALIAS_NONE` for sizes >48px.

## Testing Font Compatibility

Create a minimal test script:

```python
import gc
from presto import Presto
from picovector import PicoVector, ANTIALIAS_NONE

p = Presto()
v = PicoVector(p.display)
v.set_antialiasing(ANTIALIAS_NONE)  # safest

fonts_to_test = ['Roboto-Black.af', 'FontName.af']

for font_file in fonts_to_test:
    try:
        gc.collect()
        mem_before = gc.mem_free()
        v.set_font(font_file, 36)
        v.text(f"Testing {font_file}", 20, 100)
        gc.collect()
        mem_after = gc.mem_free()
        p.display.set_pen(p.display.create_pen(0, 200, 0))
        p.display.print(f"OK: {font_file}")
        p.update()
        print(f"{font_file}: OK (used {mem_before - mem_after}b)")
    except Exception as e:
        p.display.set_pen(p.display.create_pen(200, 0, 0))
        p.display.print(f"FAIL: {e}")
        p.update()
        print(f"{font_file}: FAIL - {e}")
```

## Using Material Symbols Icons

Don't try to convert Material Symbols to isolated .af — they have complex ligature encoding. Instead, use the bundled font:

```python
# Presto comes with this:
# Roboto-Medium-With-Material-Symbols.af (combines Roboto text + all Material Symbols)

ICONS = {
    'home': chr(0xE88A),
    'battery': chr(0xE1A4),
    'volume_up': chr(0xE050),
}

vector.set_font('Roboto-Medium-With-Material-Symbols.af', 36)
vector.text(ICONS['home'], 100, 100)  # renders home icon
```

For icon codepoints, search https://fonts.google.com/icons and look up the hex code.

## Debugging Steps

If a font crashes:

1. **Verify conversion tool**: Confirm you used Gadgetoid's 16-bit afinate, not stock alright-fonts.
   ```bash
   grep -i "16bit" /tmp/alright-fonts-16bit/afinate
   ```

2. **Test raw conversion**: Try the smallest character set:
   ```bash
   afinate --font font.ttf --quality low --characters "ABC123" test.af
   ```

3. **Test on Presto directly**: Don't assume the font works until tested:
   ```bash
   mpremote connect ... exec "v.set_font('font.af', 24); v.text('X', 0, 0)"
   ```

4. **Check Presto firmware**: Ensure Presto is on latest firmware (v0.0.6+).
   ```bash
   mpremote connect ... exec "import presto; print(presto.__version__)"
   ```

5. **Simplify rendering**: Remove ANTIALIAS_BEST, reduce font size, limit glyphs:
   ```python
   vector.set_antialiasing(ANTIALIAS_NONE)
   vector.set_font('font.af', 24)  # smaller
   vector.text('A', 0, 0)  # single glyph
   ```

## Reference for Claude

When working with Presto fonts, brief Claude with:

> Use the 16-bit afinate branch (Gadgetoid fork, not stock alright-fonts) to convert fonts. Stock afinate produces 8-bit contours that crash the Presto. Convert with `--quality medium` and test immediately on device before using in the app. If crashes occur, try `--quality low`, reduce font size, or use `ANTIALIAS_NONE`.

Save the font conversion command as an alias or shell script in your project for easy reuse.
