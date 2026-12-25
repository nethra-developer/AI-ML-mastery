import sys
from pyfiglet import Figlet
import random

figlet = Figlet()
fonts = figlet.getFonts()

if len(sys.argv) != 1 and len(sys.argv) != 3 :
    sys.exit("Invalid usage")

elif len(sys.argv) == 3 :
    if sys.argv[2] not in fonts :
        sys.exit("Invalid usage")
    if sys.argv[1] != "-f" and sys.argv[1] != "--font":
        sys.exit("Invalid usage")

if len(sys.argv) == 3 :
    figlet.setFont(font = sys.argv[2])
else:
    figlet.setFont(font = random.choice(fonts))

text = input("Input: ")
print(figlet.renderText(text))


    

    

