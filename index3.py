import random

# test = random.radiant(1, 10)
# print(test)

puzzle = []
for i in range(9):
    angka = random.randint(1, 9)
    while angka in puzzle:
        angka = random.randint(1, 9)
    puzzle.append(angka)
print("puzzle :", puzzle)