import pygame
import sys

pygame.init()

# ukuran layar
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong vs Bot")

# warna
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

clock = pygame.time.Clock()

# paddle
paddle_w, paddle_h = 10, 150
player = pygame.Rect(30, HEIGHT//2 - paddle_h//2, paddle_w, paddle_h)
bot = pygame.Rect(WIDTH-40, HEIGHT//2 - paddle_h//2, paddle_w, paddle_h)

player_speed = 10
bot_speed = 10  # semakin besar → bot makin susah

# bola
ball = pygame.Rect(WIDTH//2-10, HEIGHT//2-10, 20, 20)
ball_speed_x = 9
ball_speed_y = 9

# skor
font = pygame.font.SysFont(None, 40)
player_score = 0
bot_score = 0

# game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # ===== PLAYER CONTROL =====
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and player.top > 0:
        player.y -= player_speed
    if keys[pygame.K_s] and player.bottom < HEIGHT:
        player.y += player_speed

    # ===== BOT AI =====
    if bot.centery < ball.centery and bot.bottom < HEIGHT:
        bot.y += bot_speed
    if bot.centery > ball.centery and bot.top > 0:
        bot.y -= bot_speed

    # ===== BALL MOVEMENT =====
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # pantul atas & bawah
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed_y *= -1

    # pantul paddle
    if ball.colliderect(player) or ball.colliderect(bot):
        ball_speed_x *= -1

    # skor
    if ball.left <= 0:
        bot_score += 1
        ball.center = (WIDTH//2, HEIGHT//2)
        ball_speed_x *= -1

    if ball.right >= WIDTH:
        player_score += 1
        ball.center = (WIDTH//2, HEIGHT//2)
        ball_speed_x *= -1

    # ===== DRAW =====
    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, player)
    pygame.draw.rect(screen, WHITE, bot)
    pygame.draw.ellipse(screen, WHITE, ball)
    pygame.draw.aaline(screen, WHITE, (WIDTH//2, 0), (WIDTH//2, HEIGHT))

    # skor teks
    p_text = font.render(str(player_score), True, WHITE)
    b_text = font.render(str(bot_score), True, WHITE)
    screen.blit(p_text, (WIDTH//4, 20))
    screen.blit(b_text, (WIDTH*3//4, 20))

    pygame.display.flip()
    clock.tick(60)
