import sys
import pygame
from typing import Tuple

from src.game.engine import Engine
from .asset import get_colors, get_font


# Layout
SQUARESIZE = 80
SIDE_PANEL = 220


class TextInput:
	def __init__(self, rect: pygame.Rect, font: pygame.font.Font, text: str = ""):
		self.rect = rect
		self.font = font
		self.text = text
		self.active = False

	def handle_event(self, event):
		if event.type == pygame.MOUSEBUTTONDOWN:
			self.active = self.rect.collidepoint(event.pos)
		if self.active and event.type == pygame.KEYDOWN:
			if event.key == pygame.K_BACKSPACE:
				self.text = self.text[:-1]
			elif event.key == pygame.K_RETURN:
				self.active = False
			else:
				# append unicode char
				self.text += event.unicode

	def draw(self, surface, colors):
		pygame.draw.rect(surface, (200, 200, 200) if self.active else (160, 160, 160), self.rect)
		txt_surf = self.font.render(self.text, True, (0, 0, 0))
		surface.blit(txt_surf, (self.rect.x + 6, self.rect.y + (self.rect.height - txt_surf.get_height()) // 2))


def draw_board(screen, board, colors, offset_x=0, offset_y=SQUARESIZE):
	ROWS = board.ROWS
	COLS = board.COLS
	for c in range(COLS):
		for r in range(ROWS):
			x = offset_x + c * SQUARESIZE
			y = offset_y + r * SQUARESIZE
			pygame.draw.rect(screen, colors['board'], (x, y, SQUARESIZE, SQUARESIZE))
			cell = board.grid[r][c]
			center = (int(x + SQUARESIZE / 2), int(y + SQUARESIZE / 2))
			if cell == 0:
				pygame.draw.circle(screen, (0, 0, 0), center, int(SQUARESIZE / 2 - 6))
			elif cell == 1:
				pygame.draw.circle(screen, (255, 0, 0), center, int(SQUARESIZE / 2 - 6))
			elif cell == 2:
				pygame.draw.circle(screen, (255, 255, 0), center, int(SQUARESIZE / 2 - 6))


def draw_side_panel(screen, engine: Engine, colors, font):
	w = SIDE_PANEL
	x = screen.get_width() - w
	pygame.draw.rect(screen, (50, 50, 50), (x, 0, w, screen.get_height()))
	title = font.render("Scores", True, (255, 255, 255))
	screen.blit(title, (x + 12, 12))
	small = get_font(24)
	p1 = small.render(f"{engine.players[0].name}: {engine.players[0].score}", True, (255, 255, 255))
	p2 = small.render(f"{engine.players[1].name}: {engine.players[1].score}", True, (255, 255, 255))
	screen.blit(p1, (x + 12, 56))
	screen.blit(p2, (x + 12, 90))


def draw_button(surface, rect: Tuple[int, int, int, int], text: str, font, active: bool = True):
	color = (80, 160, 80) if active else (120, 120, 120)
	pygame.draw.rect(surface, color, rect)
	txt = font.render(text, True, (0, 0, 0))
	surface.blit(txt, (rect[0] + (rect[2] - txt.get_width()) // 2, rect[1] + (rect[3] - txt.get_height()) // 2))


def run():
	pygame.init()
	engine = Engine()
	rows = engine.board.ROWS
	cols = engine.board.COLS

	width = cols * SQUARESIZE + SIDE_PANEL
	height = (rows + 1) * SQUARESIZE
	size = (width, height)

	screen = pygame.display.set_mode(size)
	pygame.display.set_caption("Puissance 4 - Minimal")

	colors = get_colors()
	font = get_font(36)
	large = get_font(48)

	input_w = 220
	input_h = 40
	inp1 = TextInput(pygame.Rect(50, 120, input_w, input_h), get_font(28), "Red")
	inp2 = TextInput(pygame.Rect(50, 200, input_w, input_h), get_font(28), "Yellow")
	start_btn = pygame.Rect(50, 280, 140, 48)

	reset_btn = pygame.Rect(width - SIDE_PANEL + 20, 140, 180, 48)
	menu_btn = pygame.Rect(width - SIDE_PANEL + 20, 200, 180, 48)

	state = 'menu'
	hover_col = None

	clock = pygame.time.Clock()

	while True:
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				pygame.quit()
				sys.exit()

			if state == 'menu':
				inp1.handle_event(event)
				inp2.handle_event(event)
				if event.type == pygame.MOUSEBUTTONDOWN:
					if start_btn.collidepoint(event.pos):
						name1 = inp1.text.strip() or "Red"
						name2 = inp2.text.strip() or "Yellow"
						engine.set_player_names(name1, name2, reset_scores=True)
						engine.reset()
						state = 'playing'

			elif state == 'playing':
				if event.type == pygame.MOUSEMOTION:
					x, y = event.pos
					if x < cols * SQUARESIZE and y > SQUARESIZE:
						hover_col = x // SQUARESIZE
					else:
						hover_col = None

				if event.type == pygame.MOUSEBUTTONDOWN:
					x, y = event.pos
					if x < cols * SQUARESIZE and y > SQUARESIZE:
						col = x // SQUARESIZE
						success, msg = engine.drop(col)
						if success:
							if engine.winner is not None or engine.board.is_full():
								state = 'game_over'
					else:
						if reset_btn.collidepoint(event.pos):
							engine.reset()
						if menu_btn.collidepoint(event.pos):
							engine.reset()
							engine.reset_scores()
							state = 'menu'

			elif state == 'game_over':
				if event.type == pygame.MOUSEBUTTONDOWN:
					# overlay buttons
					ox = (screen.get_width() - 380) // 2
					oy = (screen.get_height() - 180) // 2
					btn_restart = pygame.Rect(ox + 20, oy + 90, 160, 56)
					btn_menu = pygame.Rect(ox + 200, oy + 90, 160, 56)
					if btn_restart.collidepoint(event.pos):
						engine.reset()
						state = 'playing'
					if btn_menu.collidepoint(event.pos):
						engine.reset()
						engine.reset_scores()
						state = 'menu'
		screen.fill(colors['background'])

		if state == 'menu':
			title = large.render("Puissance 4", True, (255, 255, 255))
			screen.blit(title, (50, 30))
			lab1 = font.render("Nom Joueur Rouge:", True, (255, 255, 255))
			lab2 = font.render("Nom Joueur Jaune:", True, (255, 255, 255))
			screen.blit(lab1, (50, 80))
			screen.blit(lab2, (50, 160))
			inp1.draw(screen, colors)
			inp2.draw(screen, colors)
			draw_button(screen, start_btn, "Start", get_font(28))

		elif state in ('playing', 'game_over'):
			pygame.draw.rect(screen, (30, 30, 30), (0, 0, cols * SQUARESIZE, SQUARESIZE))
			if state == 'playing':
				cp = engine.current_player
				label = font.render(f"À jouer: {cp.name}", True, (255, 255, 255))
				screen.blit(label, (10, 10))
			else:
				if engine.winner is not None:
					label = font.render(f"{engine.winner.name} gagne!", True, (255, 255, 255))
				else:
					label = font.render("Match nul", True, (255, 255, 255))
				screen.blit(label, (10, 10))

			if hover_col is not None and state == 'playing':
				color = (255, 0, 0) if engine.current_player.id == 1 else (255, 255, 0)
				pygame.draw.circle(screen, color, (int(hover_col * SQUARESIZE + SQUARESIZE / 2), int(SQUARESIZE / 2)), int(SQUARESIZE / 2 - 6))

			draw_board(screen, engine.board, colors, offset_x=0, offset_y=SQUARESIZE)
			draw_side_panel(screen, engine, colors, font)
			draw_button(screen, reset_btn, "Reset manche", get_font(20))
			draw_button(screen, menu_btn, "Retour menu", get_font(20))

		if state == 'game_over':
			ox = (screen.get_width() - 380) // 2
			oy = (screen.get_height() - 180) // 2
			pygame.draw.rect(screen, (20, 20, 20), (ox, oy, 380, 180))
			pygame.draw.rect(screen, (200, 200, 200), (ox, oy, 380, 180), 3)
			if engine.winner is not None:
				msg = f"{engine.winner.name} a gagné !"
			else:
				msg = "Match nul"
			txt = get_font(32).render(msg, True, (255, 255, 255))
			screen.blit(txt, (ox + 20, oy + 20))
			btn_restart = pygame.Rect(ox + 20, oy + 90, 160, 56)
			btn_menu = pygame.Rect(ox + 200, oy + 90, 160, 56)
			draw_button(screen, btn_restart, "Recommencer", get_font(24))
			draw_button(screen, btn_menu, "Retour menu", get_font(24))

		pygame.display.update()
		clock.tick(30)

