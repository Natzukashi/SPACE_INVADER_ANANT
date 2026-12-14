import math as m
import os  #module's initializing 
import random
from os.path import join

import pygame
from pygame import mixer

                                                        #initializing the program 
pygame.init()  
pygame.display.set_caption("SPACE INVADER")  
                                                        #TITLE AND ICON
BASE_DIR = os.path.dirname(os.path.abspath(__file__))   #this line is used to get the directory of the file !!
image=pygame.image.load(join(BASE_DIR,"ufo.png"))
pygame.display.set_icon(image)                   
                                                         
WIDTH=1000                                              #game window size  
HEIGHT=800
FPS=60
                                                        #creating the window for running the game
window = pygame.display.set_mode((WIDTH,HEIGHT))
bg = pygame.image.load(join(BASE_DIR,"back3.png"))
#bg = pygame.transform.scale(bga, (WIDTH, HEIGHT))
bg.fill((120, 100, 150), special_flags=pygame.BLEND_RGB_MULT)
                                                                #main player character creation 
playerimg=pygame.image.load(join(BASE_DIR,"player.png"))
player_y=700
def player(x,y):
    window.blit(playerimg,(x,y))

enemyimg=pygame.image.load(join(BASE_DIR,"enemy.png"))
# enemy_x=random.randint(0,936)
# enemy_y=random.randint(50,200)
# enemy_change_x=4.75
# enemy_change_y=0

bullet=pygame.image.load(join(BASE_DIR,"bullet.png"))
#bullet_x=0
#bullet_y=700
bullet_change_x=0
bullet_change_y=6.95

bullet_sound=mixer.Sound(join(BASE_DIR,'laser.wav'))
bullet_sound.set_volume(0.15) 
collision_sound=mixer.Sound(join(BASE_DIR,'impact1.wav'))
collision_sound.set_volume(0.15)             
#bullet_state="ready"


def enemy(x,y):
    window.blit(enemyimg,(x,y))    
                                                    

def is_collision(enemy_x,enemy_y,bullet_x,bullet_y):                           #collision checking like by using distance logic 
    distance=m.sqrt((m.pow(enemy_x-bullet_x,2))+(m.pow(enemy_y-bullet_y,2)))
    return distance < 50

def score_display(score,x,y):  # score displaying fnc
    font=pygame.font.Font('freesansbold.ttf',30) 
    score=font.render("SCORE : "+str(score),True,(120,150,100))  
    window.blit(score,(x,y))

def game_over_text(x,y):  # game over font display
    font1=pygame.font.Font('freesansbold.ttf',30) 
    df=font1.render("GAME OVER",True,(120,150,100))  
    window.blit(df,(x,y))    
    
def main(window,):                                                            # the og goat fnc which controls everthing                      
    clock=pygame.time.Clock()                                     
    bullet_x = 0                                                                           #variables ^_-
    bullet_y = 700
    bullet_state = "ready"
    enemy_x=random.randint(0,936)
    enemy_y=random.randint(50,200)
    enemy_change_x=4.75
    enemy_change_y=40
    player_x=500
    bullet_y=700
    changedvel=0
    score=0
    run = True
    text_x=10
    text_y=10
    enemy_x=[]
    enemy_y=[]
    enemy_change_x=[]
    enemy_change_y=[]
    enemy_image=[]

    for i in range(7):                                              #for generating randow enenmy so the game looks slightly diff 
        enemy_image.append(enemyimg)
        enemy_x.append(random.randint(0,936))
        enemy_y.append(random.randint(50,200))
        enemy_change_x.append(4.75)
        enemy_change_y.append(40)

    while run:
        _ = clock.tick(FPS)                                             #for controling the the frames 
        for event in pygame.event.get():
            if event.type==pygame.QUIT:                             #for getting the list of commands
                run=False
            if event.type==pygame.KEYDOWN:                          #for the key controls 
                if event.key==pygame.K_a:
                    changedvel=-5.5
                if event.key==pygame.K_d:
                    changedvel=+5.5
                if event.key==pygame.K_SPACE and bullet_state == "ready":                       #for bullet firing controls 
                    bullet_x = player_x
                    bullet_y = 700
                    bullet_state = "fire"
                    bullet_sound.play()
            if event.type == pygame.KEYUP and  (event.key == pygame.K_a or event.key == pygame.K_d):
                changedvel=0                  
        window.fill((0,0,0))
        window.blit(bg,(0,0))
        player_x += changedvel                                       #checking for boundary of spaceship so it does not go out of bounds
        if player_x<=0:                      
            player_x=0
        elif player_x>=936:
            player_x=936 
        for i in range(7):
            enemy_x[i]+=enemy_change_x[i]                          #checking for boundary of spaceship so it does not go out of bounds
            if enemy_x[i]<=0:                                      #now its checking for mutiple enemies 
                enemy_change_x[i]=4.75
                enemy_y[i]+=enemy_change_y[i]
            elif enemy_x[i]>=936:
                enemy_change_x[i]=-4.75
                enemy_y[i]+=enemy_change_y[i]
        for i in range(7):                                         #game over logic checking if the enemy reaches the player 
            if enemy_y[i]>=650:
                game_over_text(400,380)
                pygame.display.update()
                pygame.time.wait(3000)
                run=False
                break 
        if not run:  
            break      
        if bullet_state == "fire":                                 #bullet fire when the collision happens between the enemy and the bullet  
             window.blit(bullet, (bullet_x + 16, bullet_y + 10))
             bullet_y -= bullet_change_y
             for i in range(7):                   
                collision=is_collision(enemy_x[i],enemy_y[i],bullet_x,bullet_y)        
                if collision:
                    bullet_y=700
                    bullet_state="ready" 
                    score+=1
                    _ = collision_sound.play()
                    enemy_x[i]=random.randint(0,936)               #again giving them new position after the bullet has hit them 
                    enemy_y[i]=random.randint(50,200)
             if bullet_y <= 0:
                bullet_y = 700
                bullet_state = "ready"           
        player(player_x,player_y)
        for i in range(7):
            enemy(enemy_x[i], enemy_y[i])
        score_display(score,text_x,text_y)    
        pygame.display.update()
    pygame.quit()     
if __name__ == "__main__":  
    main(window)    
