# Flappy Bird – BOT ou HUMAIN avec BOUTON TACTILE
# Le joueur peut cliquer/taper sur le bouton SAUT pour jouer

import pygame
import random
import json
import os

# ---------------- INIT ----------------
pygame.init()
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 32)
big_font = pygame.font.SysFont(None, 60)

# ---------------- COULEURS ----------------
BLUE = (135, 206, 235)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (200, 50, 50)

# ---------------- CONSTANTES ----------------
bird_x = 80
bird_radius = 15
gravity = 0.35
jump_strength = -7
pipe_width = 60
pipe_gap = 220
pipe_speed = 2

# ---------------- RECORDS ----------------
SAVE_FILE = "flappy_records.json"
if os.path.exists(SAVE_FILE):
    with open(SAVE_FILE, "r") as f:
        records = json.load(f)
else:
    records = {"HUMAIN": 0, "BOT": 0}

# ---------------- CHOIX DU MODE ----------------
mode = input("Tapez 'BOT' pour que le bot joue ou 'HUMAIN' pour jouer vous-même: ").strip().upper()
if mode not in ["BOT", "HUMAIN"]:
    mode = "HUMAIN"

BOT_MODE = mode == "BOT"

# ---------------- BOUTON TACTILE ----------------
jump_button = pygame.Rect(WIDTH - 110, HEIGHT - 60, 100, 50)

# ---------------- FONCTIONS ----------------
def create_pipe():
    height = random.randint(100, 400)
    top = pygame.Rect(WIDTH, 0, pipe_width, height)
    bottom = pygame.Rect(WIDTH, height + pipe_gap, pipe_width, HEIGHT)
    return top, bottom


def reset_game():
    global bird_y, bird_velocity, pipes, score, game_over
    bird_y = HEIGHT // 2
    bird_velocity = 0
    pipes = [create_pipe()]
    score = 0
    game_over = False


def countdown():
    for t in ["3", "2", "1", "GO!"]:
        screen.fill(BLUE)
        txt = big_font.render(t, True, WHITE)
        screen.blit(txt, (WIDTH//2 - txt.get_width()//2, HEIGHT//2 - txt.get_height()//2))
        pygame.display.update()
        pygame.time.delay(600)

# ---------------- DÉMARRAGE ----------------
reset_game()
countdown()

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if not BOT_MODE and event.type == pygame.MOUSEBUTTONDOWN:
            if jump_button.collidepoint(event.pos):
                bird_velocity = jump_strength

    # ---------------- LOGIQUE ----------------
    if not game_over:
        if BOT_MODE:
            next_pipe = pipes[0]
            gap_center = next_pipe[0].height + pipe_gap // 2
            if bird_y > gap_center:
                bird_velocity = jump_strength

        bird_velocity += gravity
        bird_y += bird_velocity

        for pipe in pipes:
            pipe[0].x -= pipe_speed
            pipe[1].x -= pipe_speed

        if pipes[-1][0].x < WIDTH - 250:
            pipes.append(create_pipe())
            score += 1

        if pipes[0][0].x < -pipe_width:
            pipes.pop(0)

        if bird_y < 0 or bird_y > HEIGHT:
            game_over = True

    # ---------------- RECORD ----------------
    if game_over:
        if score > records[mode]:
            records[mode] = score
            with open(SAVE_FILE, "w") as f:
                json.dump(records, f)
        pygame.time.delay(400)
        reset_game()
        countdown()

    # ---------------- DESSIN ----------------
    screen.fill(BLUE)
    pygame.draw.circle(screen, WHITE, (bird_x, int(bird_y)), bird_radius)

    for pipe in pipes:
        pygame.draw.rect(screen, GREEN, pipe[0])
        pygame.draw.rect(screen, GREEN, pipe[1])

    # dessiner le bouton saut
    pygame.draw.rect(screen, RED, jump_button, border_radius=8)
    txt_btn = font.render("SAUT", True, WHITE)
    screen.blit(txt_btn, (jump_button.x + 20, jump_button.y + 10))

    screen.blit(font.render(f"Score : {score}", True, WHITE), (20, 20))
    screen.blit(font.render(f"Record {mode} : {records[mode]}", True, WHITE), (20, 50))

    pygame.display.update()

pygame.quit()