import pygame
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state

def log_state():
    print("Game loop running...")

def main():
    print("Starting Asteroids with pygame version: 2.6.1")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

        # Game loop
    while True:
        log_state()

        # Process events
        for event in pygame.event.get():
            pass

        # Fill the screen with black
        screen.fill("black")

        # Refresh the display
        pygame.display.flip()

if __name__ == "__main__":
    main()
