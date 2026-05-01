import pygame
from time import *
from pygame.locals import *

pygame.init()

WIDTH= 600
HEIGHT=600
x= WIDTH/2
y=HEIGHT/2
screen= pygame.display.set_mode((WIDTH,HEIGHT))
image= pygame.image.load("space.png")
image=pygame.transform.scale(image,(WIDTH,HEIGHT))
image2= pygame.image.load("rocket.png")

key=[False, False, False, False]


while y<600:
    screen.blit(image,(0,0))
    screen.blit(image2,(x,y)) 
    pygame.display.update()
    for event in pygame.event.get():
        if event.type== pygame.QUIT:
            pygame.quit()
        
        if event.type==pygame.KEYDOWN:
            if event.key== pygame.K_UP:
                key[0]=True
            elif event.key==pygame.K_DOWN:
                key[2]=True
            elif event.key== pygame.K_RIGHT:
                key[3]=True
            elif event.key== pygame.K_LEFT:
                key[1]=True
        if event.type==pygame.KEYUP:
            if event.key== pygame.K_UP:
                key[0]=False
            elif event.key==pygame.K_DOWN:
                key[2]=False
            elif event.key== pygame.K_RIGHT:
                key[3]=False
            elif event.key== pygame.K_LEFT:
                key[1]=False
    if key[0]:
        if y>0:
            y-=7
    if key[1]:
        if x>0:
            x-=5
            
    if key[2]:
        if y<536:
            y+=7
    if key[3]:
        if x<536:
            x+=5
    
    y+=1
    sleep(0.05)

    pygame.display.update()

print("gameover")