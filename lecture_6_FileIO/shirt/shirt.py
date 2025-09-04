import sys
from PIL import Image, ImageOps
import glob, os

def main():
    input_img, output_img = get_images()
    if is_png_jpeg(input_img, output_img):
        get_shirt(input_img, output_img)
    else:
        sys.exit()

def get_images():
    if len(sys.argv) < 2:
        sys.exit("Too few argument")
    elif len(sys.argv) > 3:
        sys.exit("Too much arguments")
    else:
        return sys.argv[1], sys.argv[2]
    
def is_png_jpeg(input_image, output_image):
    try:
        with open(input_image):
            pass
    except FileNotFoundError:
        sys.exit("File doesn't exist.")
    else:
        if input_image.endswith(('.PNG', '.png', ".JPEG", ".jpg")) and output_image.endswith((".PNG", ".png", ".JPEG", ".jpg")):
            if (input_image.endswith((".PNG", ".png")) and output_image.endswith((".JPEG", ".jpg"))) or (input_image.endswith((".JPEG", ".jpg")) and output_image.endswith((".PNG", ".png"))): 
                sys.exit('Input file and output file does not have the same extension')
            return True
        else:
            sys.exit("Not a PNG")

def get_shirt(input_image, output_image):
    shirt = None
    for _ in glob.glob('*.png'):
        if _ == "shirt.png":
            shirt = _
    shirt = Image.open(shirt)
    input_img = Image.open(input_image)
    input_img = ImageOps.fit(input_img, shirt.size) 
    input_img.paste(shirt, shirt)
    Image._show(input_img)
    input_img.save(output_image)

    



if __name__ == "__main__":
    main()