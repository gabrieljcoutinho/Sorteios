#Gerar numeros aleatorios viciados
import random

random.seed(1) #lista aleatoria para fixar a lista que o sistema pega do computador
print([random.randint(1, 100) for _ in range(9)])
