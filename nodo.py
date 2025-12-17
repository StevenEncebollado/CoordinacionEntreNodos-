import random
import time



class Nodo:
    def __init__(self, id):
        self.id = id
        self.vivo = True
        self.lider = False

    def __repr__(self):
        estado = "VIVO" if self.vivo else "CAÍDO"
        rol = " - LÍDER" if self.lider else ""
        return f"Nodo {self.id} ({estado}){rol}"


# Crear nodos 1 al 5
nodos = [Nodo(i) for i in range(1, 6)]


print("\n ESTADO INICIAL DE LOS NODOS:")
for n in nodos:
    print(n)


# Elegimos líder correcto (mayor ID)
lider = max(nodos, key=lambda n: n.id)
lider.lider = True
print(f"\n Líder inicial: Nodo {lider.id}")


# Simulamos caída del líder
time.sleep(1)
print("\n El líder ha fallado...")
lider.vivo = False
lider.lider = False


for n in nodos:
    print(n)


# ⚠️ Aquí ocurre el error NATURAL:
# dos nodos compiten al mismo tiempo por ser líder
time.sleep(1)
print("\n Elección descoordinada en progreso...")


candidatos = [n for n in nodos if n.vivo]


# cada nodo cree que puede ser líder
# se simula como si ambos ganaran la elección por retrasos en comunicación
ganador1 = random.choice(candidatos)
ganador2 = random.choice(candidatos)


ganador1.lider = True
ganador2.lider = True


print("\n ESTADO FINAL (con error real):")
for n in nodos:
    print(n)


print("\n ERROR OBSERVADO:")
print("Dos nodos aparecen como LÍDER al mismo tiempo debido a falta de coordinación.\n")
print("✔ Este tipo de fallo ocurre naturalmente en sistemas distribuidos sin sincronización.\n")