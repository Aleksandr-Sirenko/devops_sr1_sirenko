from generator_module import EvenOddGenerator

if __name__ == "__main__":
	gen = EvenOddGenerator()
	for _ in range(10):
		print(next(gen))
