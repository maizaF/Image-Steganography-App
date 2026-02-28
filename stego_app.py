from PIL import Image

# To hide text
def hide_text():
    img = Image.open("Q5.jpg")
    encoded = img.copy()
    width, height = img.size
    
    secret = input("Enter secret text: ") + "###"
    index = 0

    for row in range(height):
        for col in range(width):
            r, g, b = img.getpixel((col, row))

            if index < len(secret):
                char = ord(secret[index])
                r = (r & 254) | (char >> 7)
                g = (g & 254) | ((char >> 6) & 1)
                b = (b & 254) | ((char >> 5) & 1)
                index += 1

            encoded.putpixel((col, row), (r, g, b))

    encoded.save("stego_image.png")
    print("Text hidden successfully!")

# to extract text
def extract_text():
    img = Image.open("stego_image.png")
    width, height = img.size
    hidden = ""

    for row in range(height):
        for col in range(width):
            r, g, b = img.getpixel((col, row))
            char = (r & 1) << 7 | (g & 1) << 6 | (b & 1) << 5
            hidden += chr(char)

            if hidden.endswith("###"):
                print("Hidden text:", hidden[:-3])
                return

hide_text()
extract_text()