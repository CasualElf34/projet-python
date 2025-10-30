from .bord import Board
from .player import Player


class Engine:
	def __init__(self):
		self.board = Board()
		self.players = [Player(1, "Red", (255, 0, 0)), Player(2, "Yellow", (255, 255, 0))]
		self.turn = 0
		self.winner = None

	@property
	def current_player(self):
		return self.players[self.turn]

	def reset(self):
		self.board.reset()
		self.turn = 0
		self.winner = None

	def reset_scores(self):
		for p in self.players:
			p.reset_score()

	def set_player_names(self, name1: str, name2: str, reset_scores: bool = True):
		self.players[0].name = name1
		self.players[1].name = name2
		if reset_scores:
			self.reset_scores()

	def drop(self, col: int):

		if not self.board.is_valid_location(col):
			return False,

		row = self.board.get_next_open_row(col)
		if row is None:
			return False,

		player_id = self.current_player.id
		self.board.drop_piece(row, col, player_id)

		if self.board.check_win(player_id):
			self.winner = self.current_player
			self.current_player.score += 1
			return True, f"{self.current_player.name} gagne !"

		self.turn = (self.turn + 1) % len(self.players)

		if self.board.is_full():
			self.winner = None
			return True,

		return True,
