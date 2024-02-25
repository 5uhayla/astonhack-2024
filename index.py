from pygame import *
import random

init()

game_over = False
screen_height = 630
screen_width = 550
game_speed = 5
pipe_gap = 150  # horizontal gap
pipe_space = 200  # vertical gap
final_score = 0
large_font = font.SysFont('Consolas', 100)
small_font = font.SysFont('Consolas', 25)
clock = time.Clock()

display.set_caption('Untold Goose')
screen = display.set_mode((screen_width, screen_height))

class Goose():
    def __init__(self, y):
        self.x = 50
        self.y = y - 75 - 5
        self.standing_image = transform.scale(image.load("images/goose.png"), (100, 75))
        self.standing_rect = Rect(self.x, self.y, 55, 50)  # collision box
        self.jumping_image = transform.scale(image.load("images/jumping_goose.png"), (75, 50))
        self.jumping_rect = Rect(self.x, self.y, 55, 50)  # collision box
        # self.dead = False
        # self.ready = False
        self.y_gravity = 1
        self.jump_height = 20
        self.y_velocity = self.jump_height
        self.jumping = False
        
    def jump(self):
        self.jumping = True
  
    def update(self):
        if self.jumping:
            # move y position upwards
            self.y -= self.y_velocity
            # repel player down with gravity
            self.y_velocity -= self.y_gravity
            # update jumping rectangle position
            self.jumping_rect.y = self.y
            # if we return to bottom of screen, end jumping 
            if self.y_velocity < -self.jump_height:
                self.jumping = False
                self.y_velocity = self.jump_height
 
    def draw(self):
        if self.jumping:
            screen.blit(self.jumping_image, self.jumping_rect) # draw jumping goose image
        else:
            screen.blit(self.standing_image, self.standing_rect) # draw stationary goose image

class Ground():
    def __init__(self, y):
        self.x = 0 # x-coordinate
        self.y = y # y-coordinate
    
    def update(self):
        # move ground
        self.x -= game_speed
        # wrap ground around for scrolling
        if self.x <= -screen_width:
            self.x = 0

        
    def draw(self):
        grass_path = transform.scale(image.load("images/grass.png"), (screen_width, 25)) 
        screen.blit(grass_path, (self.x,screen_height-self.y))
        screen.blit(grass_path, (self.x+screen_width, screen_height-self.y))


class GameScreen():
    def __init__(self):
        self.bottom_player = Goose(screen_height)
        self.top_player = Goose(screen_height/2)
        self.bottom_ground = Ground(25)
        self.top_ground = Ground((screen_height/2)+25)
    
    def handleInput(self):
        # if the spacebar has been pressed, start jumping
        global game_over
        for e in event.get():
            if e.type == QUIT:
                game_over = True
            elif e.type == KEYDOWN:
                if e.key == K_SPACE: # and self.player.dead == False:
                    #self.player.ready = True
                    self.bottom_player.jump()
                if e.key == K_a:
                    self.top_player.jump()
    
    def update(self):
        # update player coordinates
        self.bottom_player.update() 
        self.top_player.update()

        # update ground scrolling
        self.bottom_ground.update() 
        self.top_ground.update()

        
    def draw(self):
        screen.fill((237, 190, 221)) # pink background

        player1_text = small_font.render("Player 1", True, (255,255,255))
        screen.blit(player1_text, (50, 25))
        player2_text = small_font.render("Player 2", True, (255,255,255))
        screen.blit(player2_text, (50, screen_height/2 + 30))


        # draw ground
        self.bottom_ground.draw()
        self.top_ground.draw()
        
        # draw players
        self.bottom_player.draw() 
        self.top_player.draw()

        # draw split screen
        draw.rect(screen, (0,0,0), Rect(0,0,screen_width, screen_height/2),5)
        draw.rect(screen, (0,0,0), Rect(0,screen_height/2,screen_width, screen_height/2),5)


current_screen = GameScreen()

while not game_over:
    current_screen.handleInput()
    current_screen.draw()
    current_screen.update()

    display.flip()
    time.delay(10)