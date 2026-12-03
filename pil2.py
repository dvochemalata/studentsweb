from PIL import Image

img = Image.open("./images/img4.jfif")

img = img.resize((800, 800))

img.save("./images/img5.jpg")

print("Image resized")
