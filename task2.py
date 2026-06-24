from PIL import Image

KEY = 50

def encrypt_image(input_path, output_path):
    # .convert('RGB') laga diya hai taaki grayscale images par bhi crash na ho
    img = Image.open(input_path).convert('RGB')
    pixels = img.load()

    for x in range(img.width):
        for y in range(img.height):
            r, g, b = pixels[x, y]

            r = (r + KEY) % 256
            g = (g + KEY) % 256
            b = (b + KEY) % 256

            pixels[x, y] = (r, g, b)

    img.save(output_path)
    print("Image Encrypted Successfully!")

def decrypt_image(input_path, output_path):
    # Yahan bhi .convert('RGB') add kar diya hai
    img = Image.open(input_path).convert('RGB')
    pixels = img.load()

    for x in range(img.width):
        for y in range(img.height):
            r, g, b = pixels[x, y]

            r = (r - KEY) % 256
            g = (g - KEY) % 256
            b = (b - KEY) % 256

            pixels[x, y] = (r, g, b)

    img.save(output_path)
    print("Image Decrypted Successfully!")

# Main execution
encrypt_image("input.jpg", "encrypted.png")
decrypt_image("encrypted.png", "decrypted.png")