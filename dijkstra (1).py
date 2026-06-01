# Allison Farias - Juan Pinzon

import networkx as nx
import matplotlib.pyplot as plt
import heapq

# --------------------------
# CREACION DEL GRAFO
# --------------------------

G = nx.Graph()

aristas = [
    ('A', 'B', 4),
    ('A', 'C', 3),
    ('B', 'D', 2),
    ('C', 'D', 1),
    ('C', 'E', 2),
    ('D', 'E', 5),
    ('D', 'G', 2),
    ('E', 'F', 1),
    ('F', 'G', 3)
]

for u, v, peso in aristas:
    G.add_edge(u, v, weight=peso)

# --------------------------
# ALGORITMO DIJKSTRA
# --------------------------

def dijkstra(grafo, inicio, destino):

    distancias = {nodo: float('inf') for nodo in grafo.nodes()}
    anterior = {nodo: None for nodo in grafo.nodes()}

    distancias[inicio] = 0

    cola = [(0, inicio)]
    visitados = set()

    print("\nINICIO DEL ALGORITMO")
    print("-" * 50)

    while cola:

        distancia_actual, nodo_actual = heapq.heappop(cola)

        if nodo_actual in visitados:
            continue

        visitados.add(nodo_actual)

        print(f"\nNodo seleccionado: {nodo_actual}")
        print(f"Distancia acumulada: {distancia_actual}")

        if nodo_actual == destino:
            print("\nDestino alcanzado.")
            break

        for vecino in grafo.neighbors(nodo_actual):

            peso = grafo[nodo_actual][vecino]['weight']

            nueva_distancia = distancia_actual + peso

            print(
                f"  Revisando {nodo_actual} -> {vecino}"
                f" | peso={peso}"
                f" | nuevo costo={nueva_distancia}"
            )

            if nueva_distancia < distancias[vecino]:

                print(
                    f"     ✓ Se mejora la distancia de "
                    f"{vecino}: {distancias[vecino]} -> {nueva_distancia}"
                )

                distancias[vecino] = nueva_distancia
                anterior[vecino] = nodo_actual

                heapq.heappush(
                    cola,
                    (nueva_distancia, vecino)
                )

    # Reconstruccion de ruta
    ruta = []
    actual = destino

    while actual is not None:
        ruta.append(actual)
        actual = anterior[actual]

    ruta.reverse()

    return ruta, distancias[destino]


# --------------------------
# EJECUTAR
# --------------------------

ruta, costo = dijkstra(G, 'A', 'G')

print("\n" + "=" * 50)
print("RESULTADO FINAL")
print("=" * 50)

print("Ruta mas corta:")
print(" -> ".join(ruta))

print(f"\nCosto total: {costo}")

# --------------------------
# DIBUJAR GRAFO
# --------------------------

pos = {
    'A': (0, 2),
    'B': (2, 4),
    'C': (2, 0),
    'D': (5, 2),
    'E': (5, -1),
    'F': (8, -1),
    'G': (8, 2)
}

plt.figure(figsize=(10, 6))

# Grafo completo
nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=2500,
    font_size=12,
    width=2
)

# Mostrar pesos
pesos = nx.get_edge_attributes(G, 'weight')

nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=pesos
)

# Ruta ganadora
ruta_aristas = list(zip(ruta, ruta[1:]))

nx.draw_networkx_edges(
    G,
    pos,
    edgelist=ruta_aristas,
    width=5,
    edge_color='red'
)

plt.title(
    f"Ruta mas corta: {' -> '.join(ruta)}  |  Costo = {costo}"
)

plt.axis('off')
plt.show()