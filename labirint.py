# Create your game in this file!
from pygame import*
window = display.set_mode((900, 600))
display.set_caption('Permainan pertama saya')
back = (199,210,233)
run = True


class GameSprite(sprite.Sprite):
    def __init__(self,picture,w,h,x,y):
        super().__init__()
        self.image =transform.scale(image.load(picture), (w, h))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    
    def render(self):
        window.blit(self.image, (self.rect.x,self.rect.y))

class Player(GameSprite):
    def __init__(self, picture,w,h,x,y, x_speed,y_speed):
        GameSprite.__init__(self, picture,w,h,x,y)
        self.x_speed = x_speed
        self.y_speed = y_speed
    
    def update(self):
        self.rect.x += self.x_speed
        self.rect.y += self.y_speed

class Enemy(GameSprite):
    arah = 'kanan'
    def __init__(self, picture,w,h,x,y, x_speed):
        GameSprite.__init__(self, picture,w,h,x,y)
        self.x_speed = x_speed
    
    def update(self):
        if self.arah == 'kanan':
            self.rect.x += self.x_speed
        else:
            self.rect.x -= self.x_speed

        if self.rect.x >= 800:
            self.arah = 'kiri'
        if self.rect.x <= 300:
            self.arah = 'kanan'
        


wall_1 = GameSprite('platform2_v.png',w=80,h=350,x=200,y=250)
wall_2 = GameSprite('platform2.png',w=300,h=80,x=200,y=350)
game_over = GameSprite('game-over_1.png', w=500,h=500, x=200, y=150)
pacman = GameSprite('pac-1.png', w=80, h=80, x=500, y=350)
game_win = GameSprite('thumb.jpg', w=500,h=500, x=200, y=150)
enemy = Enemy('cyborg.png', w=80, h=80, x=500, y=250, x_speed=5)
enemy1 = Enemy('cyborg.png', w=80, h=80, x=500, y=150, x_speed=5)
finish = False
monster = sprite.Group()
monster.add(enemy)
monster.add(enemy1)
hero = Player('hero.png',w=80,h=80,x=30,y=30, x_speed=0, y_speed=0)
while run:
    time.delay(50)
    window.fill(back)
    for e in event.get():
        if e.type == QUIT:
            run = False


        elif e.type == KEYDOWN:
            if e.key == K_d:
                hero.x_speed = 10
            if e.key == K_s:
                hero.y_speed = 10
            if e.key == K_w:
                hero.y_speed -= 10
            if e.key == K_a:
                hero.x_speed -= 10


        elif e.type == KEYUP:
            if e.key == K_d:
                hero.x_speed = 0
            if e.key == K_s:
                hero.y_speed = 0
            if e.key == K_w:
                hero.y_speed = 0
            if e.key == K_a:
                hero.x_speed = 0

    if not finish:
        wall_1.render()
        wall_2.render()
        hero.render()
        pacman.render()
        monster.draw(window)
        monster.update()
        hero.update()

    if sprite.collide_rect(hero,wall_1):
            game_over.render()
            finish = True
    
    if sprite.spritecollide(hero, monster, False):
            game_over.render()
            finish = True

    if sprite.collide_rect(hero,pacman):
            game_win.render()
            finish = True
    display.update()


