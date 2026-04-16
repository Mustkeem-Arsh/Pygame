import pygame
pygame.init()

pygame.display.set_mode((500,500))

exit = False

while not exit:
   for event in pygame.event.get():
    if event.type == pygame.QUIT:
        exit = True
    
    if event.type == pygame.KEYDOWN:
       if event.key == pygame.K_UP:
          print("You have pressed up arrow key")


pygame.quit()
quit()