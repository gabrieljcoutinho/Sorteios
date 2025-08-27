import numpy as np

def participantes_numpy(names):
    n = len(names)
    if n <= 2:
        raise ValueError("Precisa de pelo menos 2 participantes.")

    while True:
        receivers = np.random.permutation(names)

        if all(g != r for g, r in zip(names, receivers)):
            break

    return list(zip(names, receivers))


# --- LISTA COM 10 NOMES ---
nomes = np.array([
    "Ana Souza", "Bruno Lima", "Carla Silva", "Daniel Rocha", "Eduarda Nunes",
    "Felipe Alves", "Gustavo Pires", "Luisa Costa", "Igor Martins", "Julia Carvalho"
])

pares = participantes_numpy(nomes)

print("Amigo Secreto:")
for giver, receiver in pares:
    print(f"{giver}, {receiver}")
