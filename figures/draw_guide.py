"""Draw the explanatory GIF with Pillow and the bundled default font."""

from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SIZE = (900, 690)
BACKGROUND = "#0e1830"
INK = "#f1f5ff"
MUTED = "#aab9d6"
TEAL = "#43daba"
BLUE = "#7ca9fb"
SUBDUED = "#243658"


def draw_panel(even, frame):
    image = Image.new("RGB", SIZE, BACKGROUND)
    draw = ImageDraw.Draw(image)
    accent = TEAL if even else BLUE
    title = "Even block: low-dimensional approximation" if even else "Odd block: exact orthogonality"
    text(draw, (48, 40), "FRACTIONAL APPROXIMATION ENTROPY", 18, MUTED)
    text(draw, (48, 76), title, 34, INK)
    text(draw, (48, 132), "One binary phase, alternating endpoints", 22, MUTED)
    spans = [(49, 192, 244, 248), (244, 192, 698, 248), (698, 192, 850, 248)]
    labels = ["Prefix (m bits)", "All zeros" if even else "Independent fair bits", "Future tail"]
    for index, (left, top, right, bottom) in enumerate(spans):
        draw.rectangle((left, top, right, bottom), fill=accent if index == 1 else SUBDUED)
        draw.text(((left + right) // 2, 219), labels[index], font=ImageFont.load_default(size=21),
                  fill=BACKGROUND if index == 1 else INK, anchor="mm")
    text(draw, (48, 280), "Horizon floor(c x 2^M)" if even else "Horizon 2^M", 22, MUTED)
    statement = "Dimension at most 2^m" if even else "2^(M - m) selected orbit vectors"
    text(draw, (48, 316), statement, 27, accent)
    limit = "Normalized dimension tends to 0" if even else "Normalized dimension tends to infinity"
    text(draw, (48, 370), limit, 24, INK)
    draw_phase_slices(draw, even, frame, accent)
    return image


def text(draw, location, message, size, color):
    draw.text(location, message, fill=color, font=ImageFont.load_default(size=size))


def draw_phase_slices(draw, even, frame, accent):
    """Project three unit circles along a diagonal orbit-time axis."""
    wobble = sin(2 * pi * frame / 30)
    text(draw, (48, 428), "Unit phase across three orbit times", 21, MUTED)
    draw.line([(130, 580), (784, 490)], fill=SUBDUED, width=3)
    for index in range(3):
        center_x = 220 + index * 216
        center_y = 563 - index * 29

        def project(angle):
            offset_x = 73 * cos(angle)
            return (center_x + offset_x, center_y + 34 * sin(angle) + 0.14 * wobble * offset_x)

        ring = [project(2 * pi * step / 96) for step in range(97)]
        draw.line(ring, fill=MUTED, width=2)
        if even:
            angles = [0.55 * index + (bit - 3.5) * (0.045 + 0.01 * wobble) for bit in range(8)]
        else:
            angles = [2 * pi * index * bit / 8 for bit in range(8)]
        for angle in angles:
            x, y = project(angle)
            draw.ellipse((x - 4, y - 4, x + 4, y + 4), fill=accent)
    caption = ("Schematic phase clusters for one fixed prefix" if even
               else "D = 8 example: phases at frequencies 0, 1 and 2")
    text(draw, (48, 637), caption, 19, MUTED)


if __name__ == "__main__":
    frames = [draw_panel(even, frame) for even in (True, False) for frame in range(30)]
    target = Path(__file__).with_name("guide.gif")
    frames[0].save(target, save_all=True, append_images=frames[1:], duration=145, loop=0)
