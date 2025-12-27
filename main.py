from PIL import Image, ImageEnhance

TEMPLATE_T = [
    [1, 1, 1, 1, 1],
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0]
]

def count_letters(image_path):
    try:
        img = Image.open(image_path)
    except FileNotFoundError:
        print("File not found")
        return 0

    img = img.convert('L')
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(3.0)

    width, height = img.size
    pixels = img.load()

    count = 0

    for y in range(height - 5):
        for x in range(width - 5):
            match_found = True

            for tr in range(5):
                for tc in range(5):
                    pixel_val = pixels[x + tc, y + tr]
                    pixel_bin = 1 if pixel_val > 128 else 0
                    template_pixel = TEMPLATE_T[tr][tc]

                    if pixel_bin != template_pixel:
                        match_found = False
                        break

                if not match_found:
                    break

            if match_found:
                count += 1

    return count

if __name__ == "__main__":
    user_input = input("Enter filename: ")

    if user_input:
        total = count_letters(user_input)
        print(f"Total letters found: {total}")