# Using Built-In Fonts on Presto

Quick reference for using pre-installed fonts. No conversion needed — these fonts are already on your Presto and ready to use.

## Available Built-In Fonts

The Presto ships with these fonts:

- **Roboto-Medium.af** — standard text, 400 weight
- **Roboto-Medium-With-Material-Symbols.af** — text + 2,500 icons

These are the safest, most tested fonts for Presto development.

## Basic Usage

```python
from presto import Presto
from picovector import PicoVector

presto = Presto()
display = presto.display
vector = PicoVector(display)

# Set font and size
vector.set_font('Roboto-Medium.af', 24)

# Draw text
vector.text('Hello World', x=50, y=100)

# Update display
presto.update()
```

## Font Sizes

| Size | Use Case | Notes |
|------|----------|-------|
| 12-14 | Small labels | hard to read on Presto |
| 16-18 | UI labels | readable, good for buttons |
| 24 | Body text | standard for readable content |
| 32-36 | Headings | use sparingly, high RAM cost |
| 48+ | Large display | memory intensive, avoid ANTIALIAS_BEST |

**Recommendation**: Start with size 24 for text, 18 for labels.

## Memory-Safe Rendering

Larger fonts consume more RAM during rendering. Keep these safe:

```python
import gc

# Good — small font, single line
vector.set_font('Roboto-Medium.af', 24)
vector.text('Status: OK', 20, 100)

# Risky — large font
vector.set_font('Roboto-Medium.af', 48)
vector.text('Status: OK', 20, 100)  # may crash if memory is low

# Safe — large font with memory management
vector.set_antialiasing(ANTIALIAS_NONE)  # reduces RAM usage
vector.set_font('Roboto-Medium.af', 48)
vector.text('Status: OK', 20, 100)
```

## Using Material Symbols Icons

The bundled `Roboto-Medium-With-Material-Symbols.af` includes both text and 2,500 Material Symbols icons.

### Common Icons

```python
ICONS = {
    'home': chr(0xE88A),
    'battery_full': chr(0xE1A4),
    'volume_up': chr(0xE050),
    'cloud': chr(0xE2BD),
    'sunny': chr(0xE08D),
    'settings': chr(0xE8B8),
    'info': chr(0xE88E),
    'star': chr(0xE838),
}

vector.set_font('Roboto-Medium-With-Material-Symbols.af', 36)

# Draw icon alone
vector.text(ICONS['home'], 100, 100)

# Draw icon + label
vector.text(f"{ICONS['volume_up']} Volume", 50, 150)
```

### Find More Icon Codepoints

Browse all icons: https://fonts.google.com/icons

1. Search for icon (e.g., "battery")
2. Click the icon
3. Look for "Material Symbols" tab (not Material Design Icons)
4. The hex code is the codepoint (e.g., `E1A4`)
5. Use: `chr(0xE1A4)`

## Multi-Line Text

For longer text, render line by line:

```python
lines = [
    'Line 1',
    'Line 2',
    'Line 3',
]

vector.set_font('Roboto-Medium.af', 18)

y = 50
for line in lines:
    vector.text(line, x=20, y=y, max_width=400)
    y += 28  # line height (font size + gap)
```

## Text Layout Tips

### Centering Text

```python
# Approximate: measure text width manually or estimate
# Roboto-Medium at size 24: ~12 pixels per character (rough)

text = 'CENTER'
x = (480 - len(text) * 12) // 2  # 480 = screen width
vector.text(text, x=x, y=100)
```

### Right-Aligned Text

```python
# Right-align at x=450, size 24
text = 'Right'
x = 450 - len(text) * 12  # estimate width
vector.text(text, x=x, y=100)
```

### Text with Max Width

```python
# Wrap text to fit container (slower)
vector.text('Long text here...', x=20, y=100, max_width=440)
```

## Performance Notes

- **Safe**: size 24, single line, 5-10 glyphs
- **Watch**: size 36+, multiple lines, many glyphs per frame
- **Danger**: size 48+, ANTIALIAS_BEST, rendering every frame

If text updates are slow or app crashes during rendering:

```python
# Disable antialiasing (faster, less memory)
vector.set_antialiasing(ANTIALIAS_NONE)

# Or use smaller font
vector.set_font('Roboto-Medium.af', 18)  # instead of 36

# Or render less frequently
# (every 0.5s instead of every frame)
```

## Example: Status Display

```python
from presto import Presto
from picovector import PicoVector

p = Presto()
v = PicoVector(p.display)

# Draw header
v.set_font('Roboto-Medium.af', 18)
v.text('Status', 20, 30)

# Draw body
v.set_font('Roboto-Medium.af', 24)
v.text('Temperature: 22°C', 20, 70)
v.text('Humidity: 45%', 20, 105)

# Draw icon + label
ICONS = {'info': chr(0xE88E)}
v.set_font('Roboto-Medium-With-Material-Symbols.af', 16)
v.text(f"{ICONS['info']} Last update: 2m ago", 20, 200)

p.update()
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Text looks blurry | Use size 24+ (smaller sizes look worse) |
| Text is cut off | Use `max_width=400` or adjust x/y |
| App slows down when drawing text | Reduce font size or use ANTIALIAS_NONE |
| Can't find an icon | Check https://fonts.google.com/icons for codepoint |
| Icon doesn't render | Use chr(0xHEX) — wrong format gives blank space |

## Limits

- **Presto screen**: 480×480 pixels
- **Roboto-Medium at 24px**: ~25-30 characters per line
- **Safe rendering speed**: 2-3 text draws per frame at 30 FPS

That's it. Use Roboto, pick a size, render away.
