import pygame
import random

#Text Class
class Text():
    def __init__(self,surface,text,size,color,x,y):
        font_name = pygame.font.match_font('arial')
        self.surface=surface
        self.text=text
        self.size=size
        self.font=pygame.font.Font(font_name,self.size)
        self.color=color
        self.x=x
        self.y=y
    def draw(self):
        text_surface=self.font.render(self.text,True,self.color)
        text_rect=text_surface.get_rect()
        text_rect.midtop=(self.x,self.y)
        self.surface.blit(text_surface,text_rect)


#Player with target class
class Player(pygame.sprite.Sprite):
    def __init__(self,image,scale,x,y):
        pygame.sprite.Sprite.__init__(self)
        width = image.get_width()
        height=image.get_height()
        self.image = pygame.transform.scale(image,(int(width * scale),int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.center=(x,y)
    def update(self,target):
        if target.rect.x>self.rect.x:
            self.rect.x+=5
        if target.rect.x<self.rect.x:
            self.rect.x-=5
        if target.rect.y>self.rect.y:
            self.rect.y+=5
        if target.rect.y<self.rect.y:
            self.rect.y-=5

        if self.rect.left>1000:
            self.rect.right=0
        if self.rect.top>500:
            self.rect.bottom=0
        if self.rect.right<0:
            self.rect.left=1000
        if self.rect.bottom<0:
            self.rect.top=500


#User class (W,A,S,D)
class User(pygame.sprite.Sprite):
    def __init__(self,image,scale,x,y,speed):
        pygame.sprite.Sprite.__init__(self)
        self.speed=speed
        width = image.get_width()
        height=image.get_height()
        self.image = pygame.transform.scale(image,(int(width * scale),int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.center=(x,y)
    def update(self):
        keystate=pygame.key.get_pressed()
        if keystate[pygame.K_d]:
            self.rect.x += self.speed
        if keystate[pygame.K_a]:
            self.rect.x -= self.speed
        if keystate[pygame.K_w]:
            self.rect.y -= self.speed
        if keystate[pygame.K_s]:
            self.rect.y += self.speed

        if self.rect.right>1700:
            self.rect.right=1700
        if self.rect.left<0:
            self.rect.left=0
        if self.rect.top<0:
            self.rect.top=0
        if self.rect.bottom>1000:
            self.rect.bottom=1000



class Background(pygame.sprite.Sprite):
    def __init__(self,surface,image,scale,x,y):
        pygame.sprite.Sprite.__init__(self)
        width = image.get_width()
        height=image.get_height()
        self.surface=surface
        self.image = pygame.transform.scale(image,(int(width * scale),int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.center=(x,y)
    def draw(self):
        self.surface.blit(self.image,(self.rect.x,self.rect.y))

class Button(pygame.sprite.Sprite):
    def __init__(self, surface, image, scale, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.surface=surface
        width = image.get_width()
        height = image.get_width()
        self.image = pygame.transform.scale(image,(int(width*scale),int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.center=(x,y)
        self.clicked=False
    def draw(self):
        self.surface.blit(self.image,(self.rect.x,self.rect.y))
        pressed=False
        pos= pygame.mouse.get_pos()
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                pressed = True
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked=False
        return pressed

class Animal(pygame.sprite.Sprite):
    def __init__(self,image,scale,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.movement=0
        width = image.get_width()
        height=image.get_height()
        self.image = pygame.transform.scale(image,(int(width * scale),int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.center=(x,y)
    def update(self):
        if self.movement>=30:
            self.movement=0
            Move=random.randint(1,4)
            if Move==1:
                self.rect.x +=2
            elif Move ==2:
                self.rect.x -=2
            elif Move ==3:
                self.rect.y -=2
            else:
                self.rect.y +=2
        self.movement+=1


        if self.rect.right>1700:
            self.rect.right=1700
        if self.rect.left<0:
            self.rect.left=0
        if self.rect.top<0:
            self.rect.top=0
        if self.rect.bottom>1000:
            self.rect.bottom=1000