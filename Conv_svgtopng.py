from PIL import Image

img = Image.open("cars_top_down.png").convert("RGBA")
pixels = img.load()

for y in range(img.height):
    for x in range(img.width):
        r, g, b, a = pixels[x, y]
        if r < 30 and g < 30 and b < 30:
            pixels[x, y] = (0, 0, 0, 0)

img.save("car.png")
print("Done. car.png saved.")