from typing import List


class Board:
	ROWS = 6
	COLS = 7

	def __init__(self):
		self.grid: List[List[int]] = [[0 for _ in range(self.COLS)] for _ in range(self.ROWS)]

	def reset(self):
		self.grid = [[0 for _ in range(self.COLS)] for _ in range(self.ROWS)]

	def is_valid_location(self, col: int) -> bool:
		if col < 0 or col >= self.COLS:
			return False
		return self.grid[0][col] == 0

	def get_next_open_row(self, col: int):
		for r in range(self.ROWS - 1, -1, -1):
			if self.grid[r][col] == 0:
				return r
		return None

	def drop_piece(self, row: int, col: int, piece: int) -> None:
		self.grid[row][col] = piece

	def is_full(self) -> bool:
		return all(self.grid[0][c] != 0 for c in range(self.COLS))

	def check_win(self, piece: int) -> bool:
		# Horizontal
		for r in range(self.ROWS):
			for c in range(self.COLS - 3):
				if all(self.grid[r][c + i] == piece for i in range(4)):
					return True

		for c in range(self.COLS):
			for r in range(self.ROWS - 3):
				if all(self.grid[r + i][c] == piece for i in range(4)):
					return True

		for r in range(3, self.ROWS):
			for c in range(self.COLS - 3):
				if all(self.grid[r - i][c + i] == piece for i in range(4)):
					return True

		for r in range(self.ROWS - 3):
			for c in range(self.COLS - 3):
				if all(self.grid[r + i][c + i] == piece for i in range(4)):
					return True

		return False

	def __str__(self):
		return "\n".join(" ".join(str(cell) for cell in row) for row in self.grid)

