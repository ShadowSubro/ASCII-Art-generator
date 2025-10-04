import pyfiglet
import random
import os
from colorama import Fore, Style, init

init(autoreset=True)

colours = [Fore.RED, Fore.GREEN, Fore.YELLOW, Fore.BLUE, Fore.MAGENTA, Fore.CYAN]

intro: str = "ASCII ART GENERATOR"
intro_a: str = pyfiglet.figlet_format(intro)
print(intro_a)

figlet = pyfiglet.Figlet()
fonts = figlet.getFonts()

user_input: str = str(input(">>>"))

font = random.choice(fonts)
colour = random.choice(colours)

ascii_art = pyfiglet.figlet_format(user_input, font=font)

print(f"Font used- {font}")
print(colour + ascii_art + Style.RESET_ALL)

i = 1
while os.path.exists(f"ascii_art_{i}.txt"):
    i += 1

filename = f"ascii_art_{i}.txt"
with open(filename, "w", encoding="utf-8") as f:
    f.write(ascii_art)

print(f"Saved ASCII art to {filename}")