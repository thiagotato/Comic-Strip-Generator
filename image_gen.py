from PIL import Image, ImageDraw

class BackGroud():
    def __init__(self):
        background = Image.new("RGB", (300,300), (255, 255, 255))
        background.show()
# ellipsis ImageDraw,ellipsis()

test = BackGroud()