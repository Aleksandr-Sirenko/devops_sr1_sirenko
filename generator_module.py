class EvenOddGenerator:
	def __init__(self):
		self.state = 0

	def __iter__(self):
		return self

	def __next__(self):
		if self.state == 0:
			self.state = 1
			return "Парне"
		else:
			self.state = 0
			return "Непарне"
