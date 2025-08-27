import random
from itertools import combinations

nomes = ["Ana", "Bia", "Davi", "Bruno"]

duplas = list(combinations(nomes, 2))

# embaralhar mas sempre igual
random.seed(42)  # fixa a aleatoriedade
random.shuffle(duplas)

for dupla in duplas:
    print(dupla)
