import pygame
import time 
import random

pygame.init()
screen = pygame.display.set_mode((640, 740))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 32)
font_over = pygame.font.SysFont("arial", 72)

running = True
x, y = 320, 320
snake = [(x, y)]
dx = 20
dy = 0
score = 0
isFood = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        #sterowanie
        if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                if(dx != 0):       
                    if(my < y): dx, dy = 0, -20
                    else: dx, dy = 0, +20      
                else:              
                    if(mx < x): dx, dy = -20, 0
                    else: dx, dy = +20, 0
                
    screen.fill((0, 0, 0))

    pygame.draw.rect(screen, (255, 255, 255), (0, 650, 640, 5))
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (20, 670))
    #snake
    for seg_x, seg_y in snake:
        pygame.draw.rect(screen, (0, 255, 0), (seg_x, seg_y, 19, 19))
    
    #food
    if(isFood == False):
        food_x = random.randrange(0, 640, 20)
        food_y = random.randrange(0, 640, 20)
        poison_time = pygame.time.get_ticks()
        isFood = True
        food_type = random.randint(0, 3)
    if(food_type == 0 or food_type == 1 or food_type == 2): pygame.draw.rect(screen, (255, 0, 0), (food_x + 5, food_y + 5, 10, 10))
    else: pygame.draw.rect(screen, (255, 255, 0), (food_x + 5, food_y + 5, 10, 10))

    x += dx
    y += dy
    snake.insert(0, (x, y))
    snake.pop()
    if(x > 620 or x < 0 or y < 0 or y > 620):          
        running = False

    if(x == food_x and y == food_y):
          if(food_type != 3): 
              score += 1
              snake.append(snake[-1])
          else: score -= 1
          isFood = False
    if pygame.time.get_ticks() - poison_time > 5000 and food_type == 3: isFood = False
    if score <= -1: running = False
    pygame.display.flip()
    clock.tick(10)  

text_over = font_over.render("GAME OVER", True, (255, 0, 0))
screen.blit(text_over, text_over.get_rect(center=(320, 320)))
pygame.display.flip()
time.sleep(3)

pygame.font.quit()
pygame.quit()