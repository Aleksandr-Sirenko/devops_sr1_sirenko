from string_module import StringModule
from generator_module import EvenOddGenerator

if __name__ == "__main__":
	try:
		s1 = StringModule("WORD")
		s2 = StringModule("word")
		s3 = StringModule("Word")

		s1.print_string()
		print(s1.check_case())

		s2.print_string()
		print(s2.check_case())

		s3.print_string()
		print(s3.check_case())

		print(StringModule("smogtether").to_upper_character_list())

	except TypeError as e:
		print(f"Помилка: {e}")
		
	gen = EvenOddGenerator()
	for _ in range(10):
		print(next(gen))
