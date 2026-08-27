from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

# Match the PrismML design system palette from src/App.vue
PALETTE = {
    "bg_top":       (0xE9, 0xE4, 0xE0, 255),  # --color-bg       #E9E4E0
    "bg_bottom":    (0xE2, 0xDD, 0xD8, 255),  # --color-bg-alt   #E2DDD8
    "text":         (0x26, 0x2C, 0x35, 255),  # --color-text     #262C35
    "accent":       (0xCF, 0xBE, 0xBE, 255),  # --color-accent   #CFBEBE
}

size = 64
padding = 3
border_width = 3
radius = 14

img = Image.new("RGBA", (size, size))
draw = ImageDraw.Draw(img)

# Rounded background with subtle gradient (warm paper feel)
def draw_gradient_rounded_rect(draw, xy, radius, color_top, color_bottom):
    mask = Image.new("L", (size, size), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.rounded_rectangle(xy, radius=radius, fill=255)

    gradient = Image.new("RGBA", (size, size))
    for y in range(size):
        ratio = y / (size - 1)
        r = int(color_top[0] * (1 - ratio) + color_bottom[0] * ratio)
        g = int(color_top[1] * (1 - ratio) + color_bottom[1] * ratio)
        b = int(color_top[2] * (1 - ratio) + color_bottom[2] * ratio)
        a = int(color_top[3] * (1 - ratio) + color_bottom[3] * ratio)
        ImageDraw.Draw(gradient).line([(0, y), (size, y)], fill=(r, g, b, a))

    img.paste(gradient, (0, 0), mask)

draw_gradient_rounded_rect(
    draw,
    (padding, padding, size - padding - 1, size - padding - 1),
    radius,
    PALETTE["bg_top"],
    PALETTE["bg_bottom"],
)

# Structural border (matches the site-wide structural-border aesthetic)
draw.rounded_rectangle(
    (padding, padding, size - padding - 1, size - padding - 1),
    radius=radius,
    outline=PALETTE["text"],
    width=border_width,
)

# Try to use a nice bold system font
font_paths = [
    "/System/Library/Fonts/Helvetica.ttc",
    "/System/Library/Fonts/SFNSDisplay.ttf",
    "/System/Library/Fonts/SFNSText.ttf",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/System/Library/Fonts/Monaco.ttf",
]

font = None
for fp in font_paths:
    if os.path.exists(fp):
        try:
            font = ImageFont.truetype(fp, 26)
            break
        except Exception:
            continue

if font is None:
    font = ImageFont.load_default()

# "SS" monogram in the text color
text = "SS"
bbox = draw.textbbox((0, 0), text, font=font)
tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
x = (size - tw) / 2 - bbox[0]
y = (size - th) / 2 - bbox[1] - 2

# Subtle shadow behind text for depth
shadow_offset = 1
draw.text((x + shadow_offset, y + shadow_offset), text, fill=(0, 0, 0, 90), font=font)
# Main text
draw.text((x, y), text, fill=PALETTE["text"], font=font)

# Small accent diamond (matches the brand-mark ◆ in the NavBar)
diamond_cx, diamond_cy = 49, 17
diamond_half = 3
diamond_pts = [
    (diamond_cx, diamond_cy - diamond_half),
    (diamond_cx + diamond_half, diamond_cy),
    (diamond_cx, diamond_cy + diamond_half),
    (diamond_cx - diamond_half, diamond_cy),
]
draw.polygon(diamond_pts, fill=PALETTE["accent"])

img.save("public/favicon.png", "PNG")
print("Created favicon.png")

# Generate ICO with multiple sizes
icons = []
for s in [16, 32, 48]:
    resized = img.resize((s, s), Image.LANCZOS)
    icons.append(resized)
icons[0].save("public/favicon.ico", format="ICO", sizes=[(s, s) for s in [16, 32, 48]], append_images=icons[1:])
print("Created favicon.ico")

# Generate SVG favicon with the same design (matches palette in src/App.vue)
svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#E9E4E0;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#E2DDD8;stop-opacity:1" />
    </linearGradient>
  </defs>
  <rect x="{padding}" y="{padding}" width="{size - padding * 2}" height="{size - padding * 2}" rx="{radius}" fill="url(#bg)" stroke="#262C35" stroke-width="{border_width}"/>
  <text x="32" y="42" text-anchor="middle" font-family="Space Grotesk, Bricolage, Arial, Helvetica, sans-serif" font-size="26" font-weight="700" letter-spacing="1" fill="#262C35">SS</text>
  <rect x="46" y="14" width="6" height="6" transform="rotate(45 49 17)" fill="#CFBEBE"/>
</svg>"""

with open("public/favicon.svg", "w") as f:
    f.write(svg_content)
print("Created favicon.svg")