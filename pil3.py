from PIL import Image

img = Image.open("./images/img4.jfif")

img = img.rotate(90)
img = img.convert("RGB")
img = img.convert("L").convert("RGB")

img.save("rotated_gray.jpg")
