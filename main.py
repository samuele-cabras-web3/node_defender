from preprocess import pygame, screen, screen_rect, clock
from actors import Player
import random

# Global variables
running = True
fps = 60 # frames for second
dt = 0 # frames speed

player = Player(screen.get_width() / 2, screen.get_height() / 2)

bullets = pygame.sprite.Group()

NUM_STARS = 80
stars = [
    {
        "x": random.randint(0, screen_rect.width),
        "y": random.randint(0, screen_rect.height),
        "speed": random.uniform(60, 220),
        "size": random.choice([1, 2, 2])
    }
    for _ in range(NUM_STARS)
]

while running:
    # Normal keyboard click events
    keys = pygame.key.get_pressed()

    

    if player.fire_timer <= 0:
        player.shoot(bullets)
        player.fire_timer = player.fire_cooldown

        
    
    if keys[pygame.K_ESCAPE]:
        running = False
        
    # Let's Listen Global Window Events
    for event in pygame.event.get():
        # window x is clicked
        if event.type == pygame.QUIT:
            running = False

    dt = clock.tick(fps) / 1000 # tempo trascorso in quel frame in secinds
    
    screen.fill((0, 0, 0))

    for star in stars:
        star["y"] += star["speed"] * dt
        if star["y"] > screen.get_height():
            star["y"] = 0
            star["x"] = random.randint(0, screen.get_width())

        pygame.draw.circle(
            screen,
            (220, 220, 235),
            (int(star["x"]), int(star["y"])),
            star["size"],
        )

    # Game code start
    bullets.update(dt, screen_rect)
    player.update(dt, keys, screen_rect)

    # draw the player_surface on sreen like sticky notes
    screen.blit(
        player.image, player.rect
    )


    #Game code end

    bullets.draw(screen)
    pygame.display.flip()
    

pygame.quit()