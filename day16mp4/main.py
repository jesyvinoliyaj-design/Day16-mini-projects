class EvenIterator:
    def __init__(self, numbers):
        self.evens = [n for n in numbers if n % 2 == 0]
        self.index = 0

    def __iter__(self): return self
    def __next__(self):
        if self.index >= len(self.evens):
            raise StopIteration
        val = self.evens[self.index]
        self.index += 1
        return val

class OddIterator:
    def __init__(self, numbers):
        self.odds = [n for n in numbers if n % 2 != 0]
        self.index = 0

    def __iter__(self): return self
    def __next__(self):
        if self.index >= len(self.odds):
            raise StopIteration
        val = self.odds[self.index]
        self.index += 1
        return val

nums = [1,2,3,4,5,6,7,8,9]
print("\nEven Numbers:", list(EvenIterator(nums)))
print("Odd Numbers:", list(OddIterator(nums)))
