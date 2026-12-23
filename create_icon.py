from PIL import Image, ImageDraw
import os


def create_icon():
    size = 512
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    for y in range(size):
        ratio = y / size
        r = int(75 - ratio * 35)
        g = int(45 - ratio * 20)
        b = int(180 - ratio * 25)
        draw.line((0, y, size, y), fill=(r, g, b, 255))

    draw.rounded_rectangle(
        (25, 25, 487, 487),
        radius=100,
        fill=(91, 65, 190, 255),
        outline=(190, 165, 255, 255),
        width=8
    )

    draw.rounded_rectangle(
        (125, 75, 390, 405),
        radius=25,
        fill=(235, 225, 255, 255),
        outline=(255, 255, 255, 255),
        width=8
    )

    draw.rectangle((125, 75, 160, 405), fill=(190, 165, 240, 255))

    for y in range(145, 345, 45):
        draw.line((190, y, 345, y), fill=(135, 115, 195, 255), width=6)

    for y in range(105, 380, 38):
        draw.ellipse((135, y, 151, y + 16), fill=(80, 55, 155, 255))

    draw.rounded_rectangle(
        (330, 155, 365, 365),
        radius=16,
        fill=(65, 35, 130, 255)
    )

    draw.polygon(
        [(330, 155), (365, 155), (347, 105)],
        fill=(225, 210, 255, 255)
    )

    draw.polygon(
        [(330, 365), (365, 365), (347, 400)],
        fill=(240, 195, 100, 255)
    )

    icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "notepad.ico")

    img.save(
        icon_path,
        format="ICO",
        sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
    )

    print("Notepad icon created successfully!")
    print("Location:", icon_path)


if __name__ == "__main__":
    create_icon()