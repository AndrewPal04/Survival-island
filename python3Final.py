
#1. survival island (8)
#   -make an survivle game to be able to drink water and have to have food and shelter.
#   -user clicks trees to get wood, and metal to get scraps
#   -User click on animal to get food and get scraps to make an oven
#   -thirst bar goes up when near river, goes down in the ocean
#   -health bar, food bar, and thirst bar
#   -going up river is slow, down river is faster (chance to die.)

#MISSING: wood.png, breakButton.png, anvil.png, house.png, bearGrowl.mp3, treeBreak.mp3

#Survival Island

import pygame
from classes import Button, User, Background, Text, Animal
import random

pygame.init()
clock=pygame.time.Clock()
screen_width,screen_height=1700,1000
screen=pygame.display.set_mode((screen_width,screen_height))

# background
islandIMG=pygame.image.load("island.png")
island=Background(screen,islandIMG,1.15,850,500)

treeIMG=pygame.image.load("tree.png")
tree1=Background(screen,treeIMG,0.4,850,500)
tree2=Background(screen,treeIMG,0.4,550,300)
breakIMG=pygame.image.load("breakButton.png")
breakButton=Button(screen,breakIMG,0.25,850,850)

#Wood
woodCount=19999
woodIMG=pygame.image.load("wood.png")
wood=Background(screen,woodIMG,0.1,50,50)
woodText=Text(screen,str(woodCount),50,(139,69,19),119,15)

#Characters
personIMG=pygame.image.load("person.png")
person=User(personIMG, 0.15, 400, 400) 

foxIMG=pygame.image.load("fox.png")
fox1=Animal(foxIMG,0.1,random.randint(200,300),random.randint(300,350))
fox2=Animal(foxIMG,0.1,random.randint(600,700),random.randint(250,750))

pandaIMG=pygame.image.load("panda.png")
panda1=Animal(pandaIMG,0.1,random.randint(500,750),random.randint(350,670))

#Crafting
anvilIMG=pygame.image.load("anvil.png")
anvil=Background(screen,anvilIMG,0.1,1450,124)

houseIMG=pygame.image.load("house.png")
craftHouse=Button(screen,houseIMG,0.1,1450,200)


#Health bars

health_6=pygame.image.load("health6.png")
health_5=pygame.image.load("health5.png")
health_4=pygame.image.load("health4.png")
health_3=pygame.image.load("health3.png")
health_2=pygame.image.load("health2.png")
health_1=pygame.image.load("health1.png")

health_bars=[
    Background(screen,health_1,0.2,1600,950),
    Background(screen,health_2,0.2,1600,950),
    Background(screen,health_3,0.2,1600,950),
    Background(screen,health_4,0.2,1600,950),
    Background(screen,health_5,0.2,1600,950),
    Background(screen,health_6,0.2,1600,950)
]

#Text
health_text=Text(screen,"Health",25,(0,0,0),1600,935)
death_text=Text(screen,"Game over :)",75,(255,0,0),850,500)

house=False
healHouse=Background(screen,houseIMG,0.25,700,500)



sprite_group=pygame.sprite.Group()

sprite_group.add(island)
sprite_group.add(fox1)
sprite_group.add(fox2)
sprite_group.add(panda1)
sprite_group.add(wood)
sprite_group.add(anvil)
sprite_group.add(tree1)
sprite_group.add(tree2)
sprite_group.add(person)


player_health=5
#Game Loop
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            quit()
    #Draw background and user
    sprite_group.draw(screen)
    #update sprites
    person.update()
    fox1.update()
    fox2.update()
    panda1.update()
    #Draw health bar with text
    health_bars[player_health].draw()
    health_text.draw()
    woodText.draw()

    if player_health<0:
        death_text.draw()
        pygame.display.update()
        pygame.time.delay(5000)
        pygame.quit()
        quit()
    if pygame.sprite.collide_rect(person,fox1):
        pygame.mixer.music.load("madFox.mp3")
        pygame.mixer.music.play()
        if person.rect.x>fox1.rect.x:
            person.rect.x+=10
        if person.rect.x<fox1.rect.x:
            person.rect.x-=10
        if person.rect.y>fox1.rect.y:
            person.rect.y+=10
        if person.rect.y<fox1.rect.y:
            person.rect.y-=10
        player_health-=1

    if pygame.sprite.collide_rect(person,fox2):
        pygame.mixer.music.load("madFox.mp3")
        pygame.mixer.music.play()
        if person.rect.x>fox2.rect.x:
            person.rect.x+=10
        if person.rect.x<fox2.rect.x:
            person.rect.x-=10
        if person.rect.y>fox2.rect.y:
            person.rect.y+=10
        if person.rect.y<fox2.rect.y:
            person.rect.y-=10
        player_health-=1

    if pygame.sprite.collide_rect(person,panda1):
        pygame.mixer.music.load("bearGrowl.mp3")
        pygame.mixer.music.play()
        if person.rect.x>panda1.rect.x:
            person.rect.x+=10
        if person.rect.x<panda1.rect.x:
            person.rect.x-=10
        if person.rect.y>panda1.rect.y:
            person.rect.y+=10
        if person.rect.y<panda1.rect.y:
            person.rect.y-=10
        player_health-=2

    if pygame.sprite.collide_rect(person,tree1):
        if breakButton.draw():
            pygame.mixer.music.load("treeBreak.mp3")
            pygame.mixer.music.play()
            woodCount+=random.randint(1,3)
            woodText=Text(screen,str(woodCount),50,(139,69,19),119,15)
            tree1.rect.x=random.randint(500,1000)
            tree1.rect.y=random.randint(100,550)
    if pygame.sprite.collide_rect(person,tree2):
        if breakButton.draw():
            pygame.mixer.music.load("treeBreak.mp3")
            pygame.mixer.music.play()
            woodCount+=random.randint(1,3)
            woodText=Text(screen,str(woodCount),50,(139,69,19),119,15)
            tree2.rect.x=random.randint(500,1000)
            tree2.rect.y=random.randint(100,550)

    if pygame.sprite.collide_rect(person,anvil):
        if craftHouse.draw():
            if woodCount>=20:
                woodCount-=20
                woodText=Text(screen,str(woodCount),50,(139,69,19),119,15)
                house=True

    if house:
        if house not in sprite_group:
            sprite_group.add(healHouse)

    if pygame.sprite.collide_rect(person,healHouse):
        if player_health<5:
            player_health+=1

    pygame.display.update()
    clock.tick(67)


#Homework
#Find at least one more thing you want to add as an option to craft
#Find a picture of the item and bring it into the game and try coding it
#in like how we did the heal house.
#Also finish any last touches on the slideshow before our presentation.
#Good Luck!