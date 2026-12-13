import pygame
import sys
import math
import random

pygame.init()

pygame.mixer.init()
pygame.mixer.set_num_channels(50)

sounds = [pygame.mixer.Sound(f"BouncyBall/sfx Edit 1 Render {i+2}.wav") for i in range(8)]
for sound in sounds:
    sound.set_volume(0.25)

WIDTH,HEIGHT=960,960

screen = pygame.display.set_mode((WIDTH,HEIGHT))
screen_center = [WIDTH/2,HEIGHT/2]
pygame.display.set_caption("MY_BOUNCY_BALL")

#Physics
GRAVITY = 0.25


#Border
border_radius = 280
border_width = 5

#Ball
ball_radius = 25
ball_outline = 5 #Width
ball_pos = screen_center.copy()
ball_color = pygame.Color(255,255,255)
ball_acceleration = [0, GRAVITY]
ball_velocity = [-10, -10]


while True:
    #Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT: 
            pygame.quit()
            sys.exit()
    #Refresh
    screen.fill((0,0,0))

    #Movement
    ball_velocity[0] += ball_acceleration[0]
    ball_velocity[1] += ball_acceleration[1]
    ball_pos[0] += ball_velocity[0]
    ball_pos[1] += ball_velocity[1]

    #Ball distance from center
    dx = ball_pos[0] - screen_center[0]
    dy = ball_pos[1] - screen_center[1]
    distance_from_center = math.sqrt(dx**2 + dy**2)

    #Collision handling
    if distance_from_center >= border_radius-ball_radius:
        #collision
        normal = [dx/distance_from_center,dy/distance_from_center]
        dot_product = ball_velocity[0] * normal[0] + ball_velocity[1] * normal[1]
        reflection = [ball_velocity[0]-2*dot_product*normal[0], ball_velocity[1] - 2*dot_product*normal[1]]
        ball_velocity = [reflection[0], reflection[1]]
        ball_pos[0] = screen_center[0] +(border_radius-ball_radius) * normal[0]
        ball_pos[1] = screen_center[1] +(border_radius-ball_radius) *normal[1]
        ball_radius+=1
        channel = pygame.mixer.find_channel()
        if channel:
            channel.play(sounds[random.randrange(0,len(sounds))])

    #Draw border
    pygame.draw.circle(screen, (255,255,255), (screen_center[0],screen_center[1]), border_radius, border_width)

    #Draw ball
    #ball_color.hsva = (0,100,40,100)
    pygame.draw.circle(screen, ball_color, (ball_pos[0],ball_pos[1]), ball_radius)

    pygame.time.Clock().tick(120)
    
    pygame.display.update()
