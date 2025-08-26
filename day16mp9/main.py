class LazySquares:
    def __init__(self, numbers):
        if not numbers:
            raise ValueError("❌ No numbers provided")
        self.numbers = numbers
        self.index = 0

    def __iter__(self): return self
    def __next__(self):
        if self.index >= len(self.numbers):
            raise StopIteration
        val = self.numbers[self.index] ** 2
        self.index += 1
        return val

print("\nLazy Squares:")
nums = [2, 3, 4, 5]
for sq in LazySquares(nums):
    print(sq, end=" ")
