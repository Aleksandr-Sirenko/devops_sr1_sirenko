class StringModule:
	def __init__(self, text: str):
		if not isinstance(text, str):
			raise TypeError("Аргумент має бути рядком")
		self.text = text

	def print_string(self):
		print(self.text)

	def check_case(self):
		if self.text.isupper():
			return "Всі літери великі"
		elif self.text.islower():
			return "Всі літери малі"
		else:
			return "Змішаний регістр"

	def to_upper_character_list(self):
		return [ch.upper() for ch in self.text]
