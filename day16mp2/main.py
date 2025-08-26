class ReverseString:
    def __init__(self, text):
        if not text:
            raise ValueError("❌ Empty string not allowed")
        self.text = text
        self.index = len(text)

    def __iter__(self):
        return self

    def __next__(self):
        if self.index == 0:
            raise StopIteration
        self.index -= 1
        return self.text[self.index]

print("\nReverse String Example:")
for ch in ReverseString("Jesy"):
    print(ch, end=" ")
