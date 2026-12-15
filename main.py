import pygame

pygame.init()

screen = pygame.display.set_mode(
    (800, 600)
    )
screen_rect = screen.get_rect()
clock = pygame.time.Clock()

running = True
fps = 60 # frames for secons
dt = 0 # frames speed

player_pos = pygame.Vector2(
    (screen.get_width() / 2,screen.get_height() / 2)
) # center of the screen point type in a tuple
player_dir = pygame.Vector2(
    0,0
) # no tuple because it's stores direction
player_speed = 300 # pixels for second
player_radius = 90

player_surface = pygame.Surface(
    (player_radius*2, player_radius*2), # 180 x 180
    pygame.SRCALPHA # surface will be transparent
)
player_rect = player_surface.get_rect() # reference

pygame.draw.circle(
        player_surface, #background
        "white",
        (player_radius, player_radius), # center of surface
        radius=player_radius # pixels
)
     
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("blue")

    # Game code start

    # draw the player
    screen.blit(
        player_surface, player_rect
    )

    # Normal keyboard click events
    keys = pygame.key.get_pressed()
    
    # reset the direction
    player_dir.x, player_dir.y = 0, 0
    

    if keys[pygame.K_LEFT]:
        player_dir.x =  -1
    if keys[pygame.K_RIGHT]:
        player_dir.x = 1
    if keys[pygame.K_UP]:
        player_dir.y = -1
    if keys[pygame.K_DOWN]:
        player_dir.y = 1
    
    if player_dir.magnitude_squared() > 0: 
        player_dir = player_dir.normalize() # unitless
    player_pos += player_speed * player_dir * dt

    player_rect.center = (
        player_pos.x,
        player_pos.y
    ) # change position of center of rect

    # doesn't allow to go outside of boundary rect passed
    player_rect.clamp_ip(
        screen_rect
    )

    player_pos.update(
        player_rect.center
    )
    if keys[pygame.K_ESCAPE]:
        running = False

    #Game code end

    pygame.display.flip()
    dt = clock.tick(fps) / 1000 # tempo trascorso in quel frame in secinds

pygame.quit()