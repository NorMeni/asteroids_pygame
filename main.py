import sys
import pygame
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from constants import *

def main():
	pygame.init()

	#objects
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	clock = pygame.time.Clock()
	dt = 0

	#groups
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()

	#containers and their objects
	Shot.containers = (shots, updatable, drawable)
	Player.containers = (updatable, drawable)
	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = (updatable)
	asteroidfield = AsteroidField()
	player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

	#infinite loop to update game
	while True:
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
        			return
		screen.fill("black")
		updatable.update(dt)
		for item in asteroids:
			if item.collides_with(player):
				print("Game over!")
				sys.exit(0)
			for bullet in shots:
				if bullet.collides_with(item):
					bullet.kill()
					item.split()
		for item in drawable:
			item.draw(screen)
		pygame.display.flip()
		dt = clock.tick(60)/1000

if __name__ == "__main__":
    main()
