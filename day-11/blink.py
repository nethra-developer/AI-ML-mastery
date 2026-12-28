from PIL import Image

first = Image.open("one.png")
second = Image.open("two.png")
first.save("blink.gif", save_all=True, append_images=[second], duration=300, loop=0)