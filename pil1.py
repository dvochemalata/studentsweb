from pathlib import Path

from PIL import Image

image_path = Path(__file__).resolve().parent / "images" / "img4.jfif"
output_path = image_path.with_name("img4_rotated.jpg")

with Image.open(image_path) as image:
    rotated_image = image.rotate(90, expand=True)
    rotated_image.save(output_path)
    rotated_image.show()