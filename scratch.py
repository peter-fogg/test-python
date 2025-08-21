from PIL import Image

img = Image.open('hogsback.jpg')

for x in range(img.width):
    for y in range(img.height):
        r, g, b = img.getpixel((x, y))
        img.putpixel((x, y), (r,b,g))

img.show()