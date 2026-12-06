from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
img = Image.new("RGB", (W, H), (246, 241, 230))
d = ImageDraw.Draw(img)

def font(size, bold=False):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for n in names:
        if os.path.exists(n):
            return ImageFont.truetype(n, size)
    return ImageFont.load_default()

INK = (24, 24, 28)
RED = (178, 34, 34)
BLUE = (28, 74, 120)
TEAL = (16, 110, 100)
GOLD = (196, 138, 20)

# Masthead
d.rectangle([0, 0, W, 128], fill=INK)
d.text((36, 18), "THE WORLD IN ONE DAY", font=font(52, True), fill=(246, 241, 230))
d.text((38, 82), "Saturday 5 December 2026  -  world news in one image", font=font(27), fill=(240, 205, 120))

def wrap(text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def card(x, y, w, h, tag, color, head, body):
    d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(255, 253, 247), outline=(205, 196, 178), width=2)
    d.rounded_rectangle([x, y, x + w, y + 34], 14, fill=color)
    d.rectangle([x, y + 20, x + w, y + 34], fill=color)
    d.text((x + 16, y + 5), tag, font=font(21, True), fill=(255, 255, 255))
    cy = y + 46
    for line in wrap(head, font(30, True), w - 32):
        d.text((x + 16, cy), line, font=font(30, True), fill=INK); cy += 36
    cy += 4
    for line in wrap(body, font(23), w - 32):
        d.text((x + 16, cy), line, font=font(23), fill=(70, 68, 64)); cy += 29

# Lead story
card(28, 146, 612, 252, "CHINA", RED,
     "Fujian tunnel truck fire kills 26",
     "A burning truck in a highway tunnel in Fujian province killed 26 people, state media reported - the day's deadliest single incident.")
# flame motif
for i, (fx, fh, col) in enumerate([(520, 90, (232, 110, 30)), (560, 120, (245, 160, 40)), (598, 80, (200, 60, 30))]):
    d.polygon([(fx, 380), (fx + 18, 380 - fh), (fx + 36, 380)], fill=col)
d.rectangle([505, 378, 640, 392], fill=(60, 55, 50))

card(656, 146, 340, 252, "SPACE", BLUE,
     "China samples an asteroid",
     "Tianwen-2 touched near-Earth asteroid Kamoalewa and collected samples due back on Earth in 2027.")

card(28, 414, 312, 238, "RUSSIA", (90, 60, 120),
     "Blast at nuclear centre kills 5",
     "Five died in an explosion at the Sarov nuclear research centre, authorities said.")
card(356, 414, 312, 238, "PAKISTAN", TEAL,
     "30 hostages at Reko Diq mine",
     "Separatists seized hostages, including foreigners, at the copper-gold mine.")
card(684, 414, 312, 238, "HORMUZ", GOLD,
     "US F-16 down, pilot rescued",
     "The jet crashed near the Strait of Hormuz; a drone boat rescued the pilot off Oman.")

card(28, 668, 312, 206, "UKRAINE", BLUE,
     "Deadly Russian attack on Kyiv",
     "Russian strikes hit the capital again.")
card(356, 668, 312, 206, "HEALTH", TEAL,
     "$40 HIV shield reaches Zambia",
     "Twice-yearly lenacapavir, near-100% effective, about $40 a year.")
card(684, 668, 312, 206, "MARKETS", RED,
     "Stocks slide worldwide",
     "S&P -1.47%, Nasdaq -2.37%, Nikkei -2.70%.")

# Ticker
d.rectangle([0, 892, W, 1024], fill=INK)
d.text((36, 908), "ALSO TODAY", font=font(24, True), fill=(240, 205, 120))
ticker = ("Saudi vows response to Houthi port attack  -  "
          "Lagarde offered WEF chair  -  OECD: 3.2% growth in 2026  -  "
          "Ebola tops 12,500 cases in Africa")
cy = 944
for line in wrap(ticker, font(24), W - 72):
    d.text((36, cy), line, font=font(24), fill=(246, 241, 230)); cy += 30

img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png"), optimize=True)
print("wrote image.png", img.size)
