from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
import os

# Match the PrismML design system palette from src/App.vue
PALETTE = {
    "bg_top":       (0xE9, 0xE4, 0xE0, 255),  # color-bg       #E9E4E0
    "bg_bottom":    (0xE2, 0xDD, 0xD8, 255),  # color-bg-alt   #E2DDD8
    "text":         (0x26, 0x2C, 0x35, 255),  # color-text     #262C35
    "accent":       (0xCF, 0xBE, 0xBE, 255),  # color-accent   #CFBEBE
    "accent_dim":   (0xB8, 0xA8, 0xA8, 255),  # color-accent-dim #B8A8A8
    # Mirror grid-color rgba(38, 44, 53, 0.10) from App.vue body background
    "grid":         (0x26, 0x2C, 0x35, 26),
}

size = 64
padding = 3
border_width = 3
radius = 14

img = Image.new("RGBA", (size, size))
draw = ImageDraw.Draw(img)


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


# 1. Paper background gradient (clipped to rounded square)
draw_gradient_rounded_rect(
    draw,
    (padding, padding, size - padding - 1, size - padding - 1),
    radius,
    PALETTE["bg_top"],
    PALETTE["bg_bottom"],
)

# 2. Grid pattern overlay (echoes the body's grid-color grid lines)
grid_step = 8
for x in range(padding, size - padding, grid_step):
    draw.line([(x, padding), (x, size - padding)], fill=PALETTE["grid"], width=1)
for y in range(padding, size - padding, grid_step):
    draw.line([(padding, y), (size - padding, y)], fill=PALETTE["grid"], width=1)

# 3. Angular inner frame (echoes the clip-arrow CTA shape)
cta_pts = [(10, 46), (46, 46), (54, 54), (18, 54)]
draw.polygon(cta_pts, fill=PALETTE["accent_dim"])

# 4. Brand diamond (mirrors the navbar brand-mark)
diamond_cx, diamond_cy = 32, 32
diamond_half = 18
diamond_pts = [
    (diamond_cx, diamond_cy - diamond_half),
    (diamond_cx + diamond_half, diamond_cy),
    (diamond_cx, diamond_cy + diamond_half),
    (diamond_cx - diamond_half, diamond_cy),
]
# Outline (slightly larger) sits behind the fill so the stroke shows past it
outline_half = diamond_half + 2
outline_pts = [
    (diamond_cx, diamond_cy - outline_half),
    (diamond_cx + outline_half, diamond_cy),
    (diamond_cx, diamond_cy + outline_half),
    (diamond_cx - outline_half, diamond_cy),
]
draw.polygon(outline_pts, fill=PALETTE["text"])
draw.polygon(diamond_pts, fill=PALETTE["accent"])

# 5. Small accent dot anchoring the diamond to the grid
draw.rectangle((30, 30, 34, 34), fill=PALETTE["text"])

# 6. Structural border on top (matches the site-wide structural-border aesthetic)
draw.rounded_rectangle(
    (padding, padding, size - padding - 1, size - padding - 1),
    radius=radius,
    outline=PALETTE["text"],
    width=border_width,
)

img.save("public/favicon.png", "PNG")
print("Created favicon.png")

# Generate ICO with multiple sizes
icons = []
for s in [16, 32, 48]:
    resized = img.resize((s, s), Image.LANCZOS)
    icons.append(resized)
icons[0].save(
    "public/favicon.ico",
    format="ICO",
    sizes=[(s, s) for s in [16, 32, 48]],
    append_images=icons[1:],
)
print("Created favicon.ico")

# Generate SVG favicon with the same design (matches palette in src/App.vue)
svg_content = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {sz} {sz}">\n'
    '  <defs>\n'
    '    <linearGradient id="paper" x1="0%" y1="0%" x2="0%" y2="100%">\n'
    '      <stop offset="0%" style="stop-color:#E9E4E0;stop-opacity:1" />\n'
    '      <stop offset="100%" style="stop-color:#E2DDD8;stop-opacity:1" />\n'
    '    </linearGradient>\n'
    '    <pattern id="grid" x="0" y="0" width="8" height="8" patternUnits="userSpaceOnUse">\n'
    '      <path d="M 8 0 L 0 0 0 8" fill="none" stroke="#262C35" stroke-opacity="0.10" stroke-width="1"/>\n'
    '    </pattern>\n'
    '    <clipPath id="round">\n'
    '      <rect x="3" y="3" width="58" height="58" rx="14"/>\n'
    '    </clipPath>\n'
    '  </defs>\n'
    '  <g clip-path="url(#round)">\n'
    '    <rect x="0" y="0" width="64" height="64" fill="url(#paper)"/>\n'
    '    <rect x="0" y="0" width="64" height="64" fill="url(#grid)"/>\n'
    '  </g>\n'
    '  <rect x="3" y="3" width="58" height="58" rx="14" fill="none" stroke="#262C35" stroke-width="3"/>\n'
    '  <polygon points="10,46 46,46 54,54 18,54" fill="#B8A8A8"/>\n'
    '  <polygon points="32,12 50,32 32,52 14,32" fill="#CFBEBE" stroke="#262C35" stroke-width="3" stroke-linejoin="miter"/>\n'
    '  <rect x="30" y="30" width="4" height="4" fill="#262C35"/>\n'
    '</svg>\n'
).format(sz=size)

with open("public/favicon.svg", "w") as f:
    f.write(svg_content)
print("Created favicon.svg")