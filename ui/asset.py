import pygame


def get_colors():
	return {
		'background': (0, 0, 0),
		'board': (0, 0, 128),
		'empty': (0, 0, 0),
		'grid': (0, 0, 0),
	}


def get_font(size=24):
	try:
		return pygame.font.SysFont('arial', size)
	except Exception:
		return pygame.font.Font(None, size)
