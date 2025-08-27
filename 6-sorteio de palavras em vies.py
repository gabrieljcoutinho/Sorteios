import numpy as np

Amostra = ['Gabriel', "Gustavo", "Lucas", "Camila", "Joao", "Gabriel"]
vies = [0.1, 0.2, 0.3, 0.15, 0.15, 0.1]  # 6 valores

print(np.random.choice(Amostra, size=3, replace=True, p=vies))
