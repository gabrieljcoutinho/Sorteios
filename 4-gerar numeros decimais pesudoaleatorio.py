# gerar numeros decimais pesudoaleatorio:
import random
print([random.uniform(1,10) for _ in range(5)])

print([round(random.uniform(1, 10), 3) for _ in range(5)])
