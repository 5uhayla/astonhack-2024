from pygame import *
import random

init()

game_over = False
screen_height = 630
screen_width = 550
pipe_gap = 150 # horizontal gap
pipe_space = 200 # vertical gap
final_score = 0
large_font = font.SysFont('Consolas', 100)
small_font = font.SysFont('Consolas', 60)

display.set_caption('Untold Goose')
screen = display.set_mode((screen_width, screen_height))

class Goose():
	def __init__(self):
		self.x = 50
		self.y = screen_height - 75
		self.image = transform.scale(image.load("images/goose.png"), (100, 75))
		# collison box 
		self.rect = Rect(self.x, self.y, 55, 50)
		self.dead = False
		#self.ready = False
		self.jump_pos = 75
		self.clock = time.Clock()
		self.time = 0

	def jump(self):
		# move bird up 
		self.y = -100 
		self.x = 0 
		self.rect.move_ip(self.x, self.y)
		
    def update(self):
        if self.time > 0.0166:
            # boundaries
            ## bottom of screen boundary
            if self.rect.y >= screen_height - self.jump_pos: 
                self.rect.y = screen_height - self.jump_pos
            # highest possible jump
            if self.rect.y <= screen_height - self.jump_pos - 200:
                self.rect.y = screen_height - self.jump_pos - 200

            # bird descension
            self.y = 1 
            self.x = 0
            self.rect.move_ip(self.x, self.y)

	def draw(self):
		screen.blit(self.image, self.rect)


class GameScreen():
	def __init__(self):
		self.player = Goose()
	
	def handleInput(self):
		global game_over
		for e in event.get():
			if e.type == QUIT:
				game_over = True
			elif e.type == KEYDOWN:
				if e.key == K_SPACE and self.player.dead == False:
					self.player.ready = True
					self.time = self.clock.get_time()
					self.player.jump() 
	
	def update(self):
		global current_screen, final_score
		self.player.update()
		

	def draw(self):
		screen.fill((237, 190, 221))
		self.player.draw()
		
		
		



current_screen = GameScreen()



while not game_over:
	current_screen.handleInput()
	current_screen.draw()
	current_screen.update()

	display.flip()
	time.delay(10)