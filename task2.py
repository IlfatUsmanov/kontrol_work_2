class Answer:
	def __init__(self, points):
		if type(points) is not int or points <= 0:
			raise ValueError("Только целые положительные числа.")
		self.points = points

	def score(self):
		return self.points




class FastAnswer(Answer):
	def __init__(self, points, bonus):
		super().__init__(points)
		if type(bonus) is not int or bonus <= 0:
			raise ValueError("Только целые положительные числа.")
		self.bonus = bonus

	def score(self):
		return self.points + self.bonus


class HintAnswer(Answer):
	def __init__(self, points, penalty):
		super().__init__(points)
		if type(penalty) is not int or penalty <= 0:
			raise ValueError("Только целые положительные числа.")
		self.penalty = penalty

	def score(self):
		if self.penalty > self.points:
			return 0
		return self.points - self.penalty


class Scoreboard:
	def __init__(self):
		self.board = []

	def add(self, answer):
		if not isinstance(answer, Answer):
			raise ValueError("Это не ответ.")
		self.board.append(answer)

	def total(self):
		return sum(answer.score() for answer in self.board)

board = Scoreboard()
board.add(FastAnswer(5, 2))
board.add(HintAnswer(3, 5))

print(board.total())