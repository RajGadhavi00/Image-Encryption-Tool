from PIL import Image
import os 

KEY = 50

def encrypt_image(input_path, output_path):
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
base_dir = os.path.dirname(os.path.abspath(__file__))

encrypt_image(os.path.join(base_dir, "input.jpg"), 
              os.path.join(base_dir, "encrypted.png"))

decrypt_image(os.path.join(base_dir, "encrypted.png"), 
              os.path.join(base_dir, "decrypted.png"))
