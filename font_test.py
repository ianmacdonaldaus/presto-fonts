import gc
import utime as time
from presto import Presto
from picovector import PicoVector, Polygon, ANTIALIAS_BEST

FONTS = [
    "BebasNeue-Regular.af",
    "Poppins-Black.af",
    "BlackHanSans-Regular.af",
    "Montserrat-Black.af",
    "Oswald-Bold.af",
    "Exo2-Black.af",
    "Righteous-Regular.af",
    "Roboto-Black.af",
    "FjallaOne-Regular.af",
    "Nunito-Black.af",
    "Anton-Regular.af",
    "Geist-Black.af",
    "Inter-Black.af",
    "DMSans-Black.af",
    "Outfit-Black.af",
    "PlusJakartaSans-ExtraBold.af",
]

SAMPLE_TEXT = "Abc 123"
DISPLAY_SECS = 5

presto = Presto(ambient_light=True, full_res=True)
display = presto.display
vector = PicoVector(display)
vector.set_antialiasing(ANTIALIAS_BEST)

WIDTH, HEIGHT = display.get_bounds()

BLACK  = display.create_pen(0, 0, 0)
WHITE  = display.create_pen(255, 255, 255)
GREEN  = display.create_pen(80, 200, 80)
RED    = display.create_pen(200, 60, 60)
YELLOW = display.create_pen(255, 200, 0)
GREY   = display.create_pen(80, 80, 80)

results = []

for font_name in FONTS:
    gc.collect()
    mem_before = gc.mem_free()
    print(f"Testing: {font_name}  (free mem: {mem_before})")

    display.set_pen(BLACK)
    display.clear()

    # Status header
    display.set_pen(YELLOW)
    vector.set_font("Roboto-Medium.af", 18)
    vector.text("Font Test", 20, 30, max_width=440)

    display.set_pen(GREY)
    vector.set_font("Roboto-Medium.af", 14)
    vector.text(font_name, 20, 55, max_width=440)

    presto.update()

    try:
        vector.set_font(font_name, 100)
        display.set_pen(WHITE)
        vector.text(SAMPLE_TEXT, 20, 200, max_width=440)

        vector.set_font(font_name, 52)
        vector.text("The quick brown fox", 20, 310, max_width=440)

        vector.set_font(font_name, 32)
        vector.text("0123456789  !@#$%", 20, 390, max_width=440)

        gc.collect()
        mem_after = gc.mem_free()
        mem_used = mem_before - mem_after

        display.set_pen(GREEN)
        vector.set_font("Roboto-Medium.af", 16)
        vector.text(f"OK  mem used: {mem_used}b  free: {mem_after}b", 20, 420, max_width=440)

        results.append((font_name, "OK", mem_used))
        print(f"  OK  mem_used={mem_used}")

    except Exception as e:
        display.set_pen(RED)
        vector.set_font("Roboto-Medium.af", 16)
        vector.text(f"FAIL: {e}", 20, 420, max_width=440)
        results.append((font_name, f"FAIL: {e}", 0))
        print(f"  FAIL: {e}")

    presto.update()
    time.sleep(DISPLAY_SECS)

# Summary screen
gc.collect()
display.set_pen(BLACK)
display.clear()

display.set_pen(YELLOW)
vector.set_font("Roboto-Medium.af", 22)
vector.text("Font Test Results", 20, 35, max_width=440)

y = 70
vector.set_font("Roboto-Medium.af", 15)
for name, status, mem in results:
    short = name.replace(".af", "")
    if status == "OK":
        display.set_pen(GREEN)
        line = f"{short}  OK ({mem}b)"
    else:
        display.set_pen(RED)
        line = f"{short}  FAIL"
    vector.text(line, 20, y, max_width=440)
    y += 34

presto.update()
print("\n=== Results ===")
for name, status, mem in results:
    print(f"  {name}: {status}" + (f"  mem={mem}b" if status == "OK" else ""))
