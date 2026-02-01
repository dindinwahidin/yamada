import time
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

lyrics = [
 "Let me fly you to the moon",
 "My eyes have always",
 "Followed you around the room",
 "Cause you're the only",
 "God that I will ever need",
 "I'm holding on",
 "And waiting for the moment to find me",
]

delay = 3.4

for line in lyrics:
    clear_screen()
    print(line)
    time.sleep(delay)

clear_screen()
print("Lagu selesai!")




