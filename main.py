# TODO:Implement the min/max and luminosity brightness mappings
# TODO:Add the option to invert all the brightnesses, so dark becomes light and light becomes dark
# TODO:Print your ASCII art in glorious color


from PIL import Image
from colorama import Fore

img = Image.open("./sample.jpeg")
width, height = img.size

pixel_matrix = []

for y in range(height):
    row = []
    for x in range(width):
        pixel = img.getpixel((x, y))
        row.append(pixel)
    pixel_matrix.append(row)

for y in range(height):
    for x in range(width):
        pixel = pixel_matrix[y][x]
        pixel_sum = sum(pixel) // 3
        pixel_matrix[y][x] = pixel_sum 

sample = "`^\",:;Il!i~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"

for y in range(height):
    for x in range(width):
        pixel = pixel_matrix[y][x]
        pixel_matrix[y][x] = sample[pixel * len(sample)//256] 

for y in range(height):
    for x in range(width):
        print(Fore.GREEN + pixel_matrix[y][x]*3, end="")
    print()