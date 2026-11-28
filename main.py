import pygame
from src.ui.menu import Menu
from src.ui.plaing import Playing
from src.ui.settings import Settings
from src.core.game import Game

menu = Menu()
playing = Playing()
settings = Settings()
game = Game()
current_screen = 'menu'

clock = pygame.time.Clock()
start = True
while start:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            start = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F11:
                pygame.display.toggle_fullscreen()

        if current_screen == 'menu':
            action = menu.check_click(event)
            if action == 'play':
                current_screen = 'playing'
            elif action == 'settings':
                current_screen = 'settings'
            elif action == 'exit':
                start = False
        elif current_screen == 'playing':
            action = playing.check_click(event)
            if action == 'new game':
                current_screen = 'game'
                game.start_new_game()
            elif action == 'continue':
                current_screen = 'game'
                game.load_from_file()
            elif action == 'back':
                current_screen = 'menu'
        elif current_screen == 'settings':
            action = settings.check_click(event)
            if action == 'back':
                current_screen = 'menu'

    if current_screen == 'menu':
        menu.draw()
    elif current_screen == 'playing':
        playing.draw()
    elif current_screen == 'settings':
        settings.draw()
    elif current_screen == 'game':
        game.update_and_draw(events)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()