import pygame
import random
import math
from pygame import mixer

pygame.init()

mixer.music.load('remember the name anditko.mp3')
mixer.music.play(-1)

d = 'background.jpg'    # background image
screen_width = 700
screen_height = 500
screen = pygame.display.set_mode((screen_width, screen_height))
background = pygame.image.load(d)

pygame.display.set_caption("UFO killer")
icon = pygame.image.load('spaceship.png')
pygame.display.set_icon(icon)

player1 = 'spaceship5.png'
player_Img = pygame.image.load(player1)
playerX = 300
playerY = 420
playerX_change = 0
a = 0.5  # player speed

enemy_Img = pygame.image.load('spaceship (3).png')
enemy_Img = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_enemies = 8

b = 0.4 # enemyX_change
c = 30 # enemyY_change

for i in range(num_enemies):
    enemy_Img.append(pygame.image.load('ufo.png'))
    enemy_Img.append(pygame.image.load('ufo6.png'))
    enemyX.append(random.randint(0, 620))
    enemyY.append(random.randint(0, 80))
    enemyX_change.append(b)
    enemyY_change.append(c)
    def enemy(x, y, i):
        screen.blit(enemy_Img[i], (x, y))

bullet_Img = pygame.image.load('laser.png')
bulletX = 300
bulletY = 425
bulletX_change = 0
bulletY_change = 10
bullet_state = "ready"

score_value = 0
font = pygame.font.Font('the poster king.otf', 30)
textX = 3
textY = 3

game_over_font = pygame.font.Font('yellow rabbit.otf', 80)
def game_over_text():
    game_over_text = game_over_font.render("G A M E  O V E R !", True, (255, 255, 255))
    screen.blit(game_over_text, (120, 200))

level_change_font = pygame.font.Font('the poster king.otf',30)
TextX = 300
TextY = 5
def level_change(x,y):
    if score_value<10:
        level_1 = level_change_font.render("LEVEL 1 ", True, (255, 255, 255))
        screen.blit(level_1, (x, y))
    elif score_value>=10 and score_value<20:
        level_2 = level_change_font.render("LEVEL 2 ", True, (255, 255, 255))
        screen.blit(level_2, (x, y))
    else:
        level_3 = level_change_font.render("LEVEL 3 ", True, (255, 255, 255))
        screen.blit(level_3, (x, y))


def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bullet_Img, (x + 14.5, y - 28))

def player(x, y):
    screen.blit(player_Img, (x, y))

def iscollision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt((math.pow(enemyX - bulletX, 2)) + (math.pow(enemyY - bulletY, 2)))
    if distance < 30:
        return True
    else:
        return False

def show_score(x, y):
    score = font.render(" score : " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))

ending_font = pygame.font.Font('the poster king.otf',25)
text_X = 120
text_Y = 200
def ending(x,y):
    ending = ending_font.render("HURRY!!  VICTORY!!  You killed all the enemies.",True,(255,255,255))
    screen.blit(ending,(x,y) )

running = True
while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -a
            if event.key == pygame.K_RIGHT:
                playerX_change = a
            if event.key == pygame.K_SPACE:
                if bullet_state == "ready":
                    bullet_sound = mixer.Sound('heat vision.wav')
                    bullet_sound.play()
                    bulletX = playerX
                    fire_bullet(playerX, bulletY)
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                playerX_change = 0

    playerX += playerX_change
    if playerX <= 0:
        playerX = 0
    elif playerX >= 620:
        playerX = 620

    for i in range(num_enemies):
        if enemyY[i] > 380:
            for j in range(num_enemies):
                enemyY[j] = 2000
            game_over_text()
            break
        elif score_value == 30:
            win_sound = mixer.Sound('applause8.wav')
            win_sound.play()
            ending(text_X,text_Y)
            break

        enemyX[i] += enemyX_change[i]
        if enemyX[i] <= 0:
            enemyX_change[i] = b
            enemyY[i] += enemyY_change[i]
        elif enemyX[i] >= 635:
            enemyX_change[i] = -b
            enemyY[i] += enemyY_change[i]

        collision = iscollision(enemyX[i], enemyY[i], bulletX, bulletY)
        if collision:
            explosion_sound = mixer.Sound('explosion.wav')
            explosion_sound.play()
            bulletY = 420
            bullet_state = "ready"
            score_value += 1
            if score_value<10:

                level_change(TextX,TextY)
                player_Img = pygame.image.load(player1)
                a = 0.5
                b = 0.4
                c = 45
                num_enemies = 4
            elif score_value>=10 and score_value<20:
                d = 'background2.jpg'
                background = pygame.image.load(d)
                level_change(TextX,TextY)
                player1= 'spaceship (1).png'
                player_Img = pygame.image.load(player1)
                a = 0.6
                b = 0.5
                c = 60
                num_enemies = 6
            else:
                d = 'background3.jpg'
                background = pygame.image.load(d)
                level_change(TextX,TextY)
                player1 = 'spaceship (2).png'
                player_Img = pygame.image.load(player1)
                a = 0.7
                b = 0.6
                c = 70
                num_enemies = 8
            enemyX[i] = random.randint(0, 620)
            enemyY[i] = random.randint(0, 80)
        enemy(enemyX[i], enemyY[i], i)

    if bulletY <= 25:
        bulletY = 420
        bullet_state = "ready"

    if bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change

    level_change(TextX,TextY)
    show_score(textX, textY)
    player(playerX, playerY)
    pygame.display.update()











