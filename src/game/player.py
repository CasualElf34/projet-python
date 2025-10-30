class Player:
	def __init__(self, id: int, name: str, color):
		self.id = id
		self.name = name
		self.color = color
		self.score = 0

	def reset_score(self):
		self.score = 0

	def __repr__(self):
		return f"Player(id={self.id}, name={self.name}, score={self.score})"
