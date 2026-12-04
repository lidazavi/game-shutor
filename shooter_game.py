#Создай собственный Шутер!

from pygame import *
from random import randint 
from time import time as timer
class GameSprite(sprite.Sprite):
    def __init__(self, image_player, player_x, player_y, w, h,  player_speed):
        super().__init__()
        self.image = transform.scale(image.load(image_player), (w, h))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys_pressed[K_d] and self.rect.x < 635:
            self.rect.x += self.speed
    def fire(self):
        bul = Buller('bullet.png', self.rect.centerx, self.rect.top, 15, 20, 15)
        buller_group.add(bul)


class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > 500:
            self.rect.y = randint(-40, -10)
            self.rect.x = randint(0, 620)
            lost = lost + 1

class Buller(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()

class Asteroid(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > 500:
            self.rect.y = randint(-40, -10)
            self.rect.x = randint(0, 620)

window = display.set_mode((700, 500))
display.set_caption('pygame window')
background = transform.scale(image.load('galaxy.jpg'), (700, 500))

mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()

bul_fire = mixer.Sound('fire.ogg')


clock = time.Clock()

game = True
finish = False

player_r = Player('rocket.png', 300, 400, 80, 100, 10)

monsters = sprite.Group()

asteroids = sprite.Group()
for i in range(2):
    asteroid = Asteroid('asteroid.png', randint(0, 620), randint(-40, -10), 80, 50, randint(1, 4))
    asteroids.add(asteroid)

buller_group = sprite.Group()

for i in range(5):
    enemy = Enemy('ufo.png', randint(0, 620), randint(-40, -10), 80, 50, randint(1, 4))
    monsters.add(enemy)

heath = 3
num_fire = 0
rel_time = False

lost = 0
score = 0
font.init()
font1 = font.SysFont('Arial', 36)
font2 = font.SysFont('Arial', 50)
win = font2.render('YOU WIN', 1, (0, 255, 0))
lose1 = font2.render('YOU LOSE', 1, (255, 0, 0))

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type ==KEYDOWN:
            if e.key == K_SPACE:
                if num_fire < 10 and rel_time == False:
                    player_r.fire()
                    bul_fire.play()
                    num_fire += 1
                elif num_fire >= 10 and rel_time == False:
                    start_time = timer()
                    rel_time = True
    if finish != True:
        window.blit(background, (0, 0))
        player_r.update()
        player_r.reset()
        monsters.update()
        monsters.draw(window)
        buller_group.update()
        buller_group.draw(window)
        asteroids.update()
        asteroids.draw(window)
        sprites_list = sprite.groupcollide(monsters, buller_group, True, True)
        
        for monster in sprites_list:
            score += 1
            monster_2 = Enemy('ufo.png', randint(0, 620), randint(-40, -10), 80, 50, randint(1, 4))
            monsters.add(monster_2)

        if sprite.spritecollide(player_r, asteroids, True):
            heath -= 1
            asteroid = Asteroid('asteroid.png', randint(0, 620), randint(-40, -10), 80, 50, randint(1, 4))
            asteroids.add(asteroid)

        if score > 10:
            finish = True
            window.blit(win, (250, 230))
        
        if lost >= 10:
            finish = True
            window.blit(lose1, (250, 230))

        if rel_time == True:
            cur_time = timer()
            if cur_time - start_time < 3:
                real_text = font1.render('Перезарядка', 1, (255, 0, 0))
                window.blit(real_text, (260, 460))
            else:
                num_fire = 0
                rel_time = False


        text_lose = font1.render('Пропущено: ' + str(lost), 1, (255, 255, 255))
        window.blit(text_lose, (10, 50))
        text_score = font1.render('Счёт: ' + str(score), 1, (255, 255, 255))
        window.blit(text_score, (10, 13))
        text_heath = font1.render(str(heath), 1, (255, 255, 255))
        window.blit(text_heath, (650, 10))
    display.update()
    clock.tick(60)