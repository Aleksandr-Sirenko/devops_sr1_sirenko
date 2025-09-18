import unittest
from string_module import StringModule
from generator_module import EvenOddGenerator

class TestStringModule(unittest.TestCase):
	def test_print_and_case(self):
		s = StringModule("TEST")
		self.assertEqual(s.check_case(), "Всі літери великі")

		s = StringModule("test")
		self.assertEqual(s.check_case(), "Всі літери малі")

		s = StringModule("Test")
		self.assertEqual(s.check_case(), "Змішаний регістр")

	def test_upper_list(self):
		s = StringModule("test")
		self.assertEqual(s.to_upper_character_list(), ["T", "E", "S", "T"])

class TestEvenOddGenerator(unittest.TestCase):
	def test_even_odd(self):
		gen = EvenOddGenerator()
		self.assertEqual(next(gen), "Парне")
		self.assertEqual(next(gen), "Непарне")
		self.assertEqual(next(gen), "Парне")
		self.assertEqual(next(gen), "Непарне")

if __name__ == "__main__":
	unittest.main()
