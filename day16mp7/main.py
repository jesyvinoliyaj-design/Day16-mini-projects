print("\nFile Line Reader:")

with open("sample.txt", "w") as f:
    f.write("Jesy\n\nLiya\nVino\n\nJohn Kennedy\n")

with open("sample.txt", "r") as f:
    it = iter(f)
    while True:
        try:
            line = next(it).strip()
            if line:
                print(line)
        except StopIteration:
            break
