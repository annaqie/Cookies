import pygame, sys
from pygame import mixer
import random
import math

#judul
pygame.display.set_caption('Cookies')

# initialize Pygame
pygame.init()

# set up the window size
screen_width = 700
screen_height = 600
kotak_tengah = pygame.Surface([650, 550])
kotak_tengah.fill((239, 224, 187))
screen = pygame.display.set_mode((screen_width, screen_height))

# set up the font
font = pygame.font.Font('DelightCoffee.ttf', 48)

# set up the text labels
play_label = font.render("PLAY", True, (100, 30, 10))
play_rect = play_label.get_rect(center=(screen_width/2, 250))

retry_label = font.render("QUIT", True, (100, 30, 10))
retry_rect = retry_label.get_rect(center=(screen_width/2, 350))

# main game loop
running = True
while running:
    # check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            # check if the user clicked on the play or retry button
            if play_rect.collidepoint(pygame.mouse.get_pos()):
                # start the game
                # nyalain
                pygame.init()
                clock = pygame.time.Clock()

                # judul dan ikon
                pygame.display.set_caption('Cookies')
                icon = pygame.image.load('biskuit.png')
                pygame.display.set_icon(icon)

                # layar
                layar = pygame.display.set_mode((700, 600))
                kotak_tengah = pygame.Surface([650, 550])
                kotak_tengah.fill((239, 224, 187))

                # background music
                musicBG = mixer.Sound('soundtrackk.wav')
                musicBG.play(0)

                # cookie
                cookie = pygame.image.load('biskuit.png')
                cookie_x, cookie_y = 320, 260
                cookie_x_changes, cookie_y_changes = 0, 0


                def cookies(x, y):
                    layar.blit(cookie, (x, y))


                # milk
                milk = pygame.image.load('milk.png')
                milk_x = random.randint(200, 500)
                milk_y = random.randint(50, 400)


                def milks(x, y):
                    layar.blit(milk, (x, y))


                # logo milk kecil
                milkkecil = pygame.image.load('milkkecil.png')


                def milkkecill(x, y):
                    layar.blit(milkkecil, (x, y))


                # kena
                def kena(cookieX, cookieY, milkX, milkY):
                    jarak = math.sqrt((math.pow(milkY - cookieY, 2)) + (math.pow(milkX - cookieX, 2)))
                    if jarak < 60:
                        return True
                    else:
                        return False


                # skor
                skor = 0
                font = pygame.font.Font('DelightCoffee.ttf', 25)
                skor_x = 60
                skor_y = 35

                def tunjukin_skor(x, y):
                    score = font.render(f'x{skor}', True, (100, 30, 10))
                    layar.blit(score, (x, y))


                TeksKalahFont = pygame.font.Font('DelightCoffee.ttf', 45)
                def Tulisankalah():
                    TeksKalah = TeksKalahFont.render(f'You Lose!', True, (255, 255, 255))
                    screen.blit(TeksKalah, (130, 100))


                while True:
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            pygame.QUIT
                            sys.exit()

                        # Music dan SoundEffect
                        musicCookie = mixer.Sound('bite.wav')
                        musicKalah = mixer.Sound('lagukalah.wav')
                        musicSusu = mixer.Sound('pop.wav')

                        kenak = kena(cookie_x, cookie_y, milk_x, milk_y)

                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_LEFT:
                                cookie_x_changes = -5
                                musicCookie.play(0)
                            if event.key == pygame.K_RIGHT:
                                cookie_x_changes = 5
                                musicCookie.play(0)
                            if event.key == pygame.K_DOWN:
                                cookie_y_changes = 5
                                musicCookie.play(0)
                            if event.key == pygame.K_UP:
                                cookie_y_changes = -5
                                musicCookie.play(0)

                    kenak = kena(cookie_x, cookie_y, milk_x, milk_y)
                    if kenak:
                        milk_x = random.randint(200, 500)
                        milk_y = random.randint(50, 400)
                        musicSusu.play(0)
                        skor += 1
                        if cookie_x_changes < 0:
                            if event.key == pygame.K_LEFT:
                                cookie_x_changes -= 2
                                musicCookie.play(0)
                        if cookie_x_changes > 0:
                            if event.key == pygame.K_RIGHT:
                                cookie_x_changes += 2
                                musicCookie.play(0)
                        if cookie_y_changes > 0:
                            if event.key == pygame.K_DOWN:
                                cookie_y_changes += 2
                                musicCookie.play(0)
                        if cookie_y_changes < 0:
                            if event.key == pygame.K_UP:
                                cookie_y_changes -= 2
                                musicCookie.play(0)


                    # nunjukin speed
                    showSpeedX = abs(cookie_x_changes)
                    showSpeedY = abs(cookie_y_changes)
                    terbesar = []
                    if showSpeedX >= showSpeedY:
                        terbesar.append(showSpeedX)
                    if showSpeedY >= showSpeedX:
                        terbesar.append(showSpeedY)


                    def tunjukin_speed(x, y):
                        speed = font.render(f'speed: {int(terbesar[0])} milk/s', True, (100, 60, 10))
                        if terbesar[0] == 5:
                            speed = font.render(f'speed: {int(terbesar[0])} milk/s', True, (0, 204, 0))
                        if terbesar[0] == 7:
                            speed = font.render(f'speed: {int(terbesar[0])} milk/s', True, (255, 128, 0))
                        if terbesar[0] == 9:
                            speed = font.render(f'speed: {int(terbesar[0])} milk/s', True, (255, 0, 0))
                        if terbesar[0] >= 11:
                            speed = font.render(f'speed: {int(terbesar[0])} milk/s', True, (153, 0, 153))

                        layar.blit(speed, (x, y))


                    # Kalah
                    kalah = False

                    cookie_y += cookie_y_changes
                    if cookie_y > 536 or cookie_y < 23:
                        kalah = True
                        cookie_y_changes = 0
                        cookie_x_changes = 0
                        if kalah:
                            musicCookie.stop()
                            musicKalah.play(0)
                            cookie_x, cookie_y = (320, 260)
                            skor = 0
                            musicBG.stop()
                            break

                    cookie_x += cookie_x_changes
                    if cookie_x < 24 or cookie_x > 636:
                        kalah = True
                        cookie_y_changes = 0
                        cookie_x_changes = 0
                        if kalah:
                            musicCookie.stop()
                            musicKalah.play(0)
                            cookie_x, cookie_y = (320, 260)
                            skor = 0
                            musicBG.stop()
                            break


                    layar.fill((100, 30, 10))
                    layar.blit(kotak_tengah, (25, 25))
                    layar.blit(cookie, (cookie_x, cookie_y))
                    cookies(cookie_x, cookie_y)
                    milks(milk_x, milk_y)
                    milkkecill(30, 35)
                    tunjukin_skor(skor_x, skor_y)
                    tunjukin_speed(30, 540)

                    pygame.display.update()
                    pygame.display.flip()
                    clock.tick(60)
            elif retry_rect.collidepoint(pygame.mouse.get_pos()):
                running = False

    # fill the screen with black
    screen.fill((100,30,10))

    # draw the text labels
    screen.blit(kotak_tengah, (25, 25))
    screen.blit(play_label, play_rect)
    screen.blit(retry_label, retry_rect)


    # update the screen
    pygame.display.flip()

# quit Pygame
pygame.quit()

