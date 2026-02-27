import pygame   
import random

# Initialize Pygame
pygame.init()

# Set up display
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Ping Pong Game")

# Define colors
black = (0, 0, 0)
white = (255, 255, 255)

# Define paddle and ball properties
paddle_width, paddle_height = 10, 100
ball_size = 15
paddle_speed = 10
ball_speed_x, ball_speed_y = 5, 5

# Initialize paddles and ball
player1 = pygame.Rect(30, (height // 2) - (paddle_height // 2), paddle_width, paddle_height)
player2 = pygame.Rect(width - 40, (height // 2) - (paddle_height // 2), paddle_width, paddle_height)
ball = pygame.Rect(width // 2, height // 2, ball_size, ball_size)

# Game loop
running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move paddles
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and player1.top > 0:
        player1.y -= paddle_speed
    if keys[pygame.K_s] and player1.bottom < height:
        player1.y += paddle_speed
    if keys[pygame.K_UP] and player2.top > 0:
        player2.y -= paddle_speed
    if keys[pygame.K_DOWN] and player2.bottom < height:
        player2.y += paddle_speed

    # Move the ball
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # Ball collision with top and bottom
    if ball.top <= 0 or ball.bottom >= height:
        ball_speed_y = -ball_speed_y

    # Ball collision with paddles
    if ball.colliderect(player1) or ball.colliderect(player2):
        ball_speed_x = -ball_speed_x

    # Ball reset when out of bounds
    if ball.left <= 0 or ball.right >= width:
        ball.x = width // 2
        ball.y = height // 2
        ball_speed_x = random.choice((-5, 5))
        ball_speed_y = random.choice((-5, 5))

    # Fill screen and draw paddles and ball
    screen.fill(black)
    pygame.draw.rect(screen, white, player1)
    pygame.draw.rect(screen, white, player2)
    pygame.draw.ellipse(screen, white, ball)

    # Update display
    pygame.display.flip()
    clock.tick(60)

# Quit Pygame
pygame.quit()
