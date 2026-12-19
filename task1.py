class Gain:
	def __init__(self, level):
		self.level = level

	@property
	def level(self):
		return self.__level

	@level.setter
	def level(self, new_level):
		if type(new_level) is not int or not(-12 <= new_level <= 12):
			raise ValueError("Только чётные целые числа от -12 до 12 включительно.")
		self.__level = new_level

	def turn(self, steps):
		if type(steps) is not int:
			raise ValueError("Только чётные целые числа.")
		if not(-12 <= self.__level + 2 * steps <= 12):
			raise ValueError("Превышен диапазон от -12 до 12 включительно.")
		self.__level += 2 * steps


gain = Gain(-8)
gain.turn(3)

print(gain.level)

gain.level = 10
gain.turn(1)

print(gain.level)