# Material Symbols Icons for Presto App

## Using Material Symbols Icons

The Presto has `Roboto-Medium-With-Material-Symbols.af` which includes ~2,500 Material Symbols icons plus regular text glyphs. Icons are accessed by Unicode codepoint (Private Use Area E000-F8FF).

## Icon Codepoints

For your app, create icons using `chr()` with these hex codepoints:

```python
# Create icons using chr() and hex codepoints
ICONS = {
    'home': chr(0xE88A),
    'battery_full': chr(0xE1A4),
    'volume_up': chr(0xE050),
    'volume_down': chr(0xE04D),
    'skip_next': chr(0xE044),      # music forward
    'skip_previous': chr(0xE045),  # music back
    'sunny': chr(0xE08D),
    'cloud': chr(0xE2BD),
    'partly_cloudy': chr(0xE803),
    'light_rain': chr(0xE2CC),
    'heavy_rain': chr(0xE37B),
    'lightbulb': chr(0xE0F0),
    'settings': chr(0xE8B8),
    'info': chr(0xE88E),
    'star': chr(0xE838),
}
```

## Example Usage

```python
from presto import Presto
from picovector import PicoVector

presto = Presto()
display = presto.display
vector = PicoVector(display)

# Draw an icon
vector.set_font('Roboto-Medium-With-Material-Symbols.af', 48)
vector.text(ICONS['home'], 100, 100)  # renders home icon at size 48

# Draw text + icon together
vector.set_font('Roboto-Medium-With-Material-Symbols.af', 24)
vector.text(f"{ICONS['volume_up']} Volume", 50, 50)  # icon + label

# Use in UI elements
presto.update()
```

## Finding More Icons

All Material Symbols icons are documented at:
https://fonts.google.com/icons

Search for any icon name (e.g., "battery", "weather", "music"), note the icon name from the Material Symbols column, then look up its Unicode codepoint. The codepoint maps directly to the character in the font.

**Note**: Codepoints are in the Private Use Area (E000-F8FF). If Google's documentation shows the icon in Material Design Icons, verify it's the same in Material Symbols.

## Font File Location

- `Roboto-Medium-With-Material-Symbols.af` — already on Presto
- Contains full Material Symbols set + Roboto text glyphs
- Use for all UI text + icons in one consistent font
