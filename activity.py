import pygame, random, time

# setup pygame window

pygame.init()   # background start
screen_size = (800, 600)    # width and height for the screen
screen = pygame.display.set_mode(screen_size)
pygame.display.set_caption('Square')

# Square stuff

square_position = [400, 300, 50, 50]    # X, Y, W, H
# square_position.append('square') # [400, 300, 50, 50, 'square']
# if 'square' in square_position:
#     square_position.remove('square') # [400, 300, 50, 50]
# else:
#     print('No square found')
square_color = [255, 0, 0]  # red square

# Game loop

start_time = time.time()
running = True
while running:
    # check all the captured events for a QUIT
    # set running to false so the go while running exists
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                square_position[1] -= 10
            if event.key == pygame.K_s:
                square_position[1] += 10
            if event.key == pygame.K_a:
                square_position[0] -= 10
            if event.key == pygame.K_d:
                square_position[0] += 10

    current_time = time.time()
    elapsed_time = current_time - start_time
    if elapsed_time >= 0.25:
        square_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        start_time = time.time()

    pygame.draw.rect(screen, square_color, square_position)

    pygame.display.update()