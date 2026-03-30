# ============================================
# Sistema Inteligente de Rutas - A* (Soacha)
# ============================================

import heapq

# Grafo: estaciones y costos (distancia simulada)
grafo = {
    "San Mateo": {"León XIII": 2, "Terreros": 4},
    "León XIII": {"San Mateo": 2, "Terreros": 2},
    "Terreros": {"León XIII": 2, "Portal del Sur": 3},
    "Portal del Sur": {"Terreros": 3, "Bosa": 2},
    "Bosa": {}
}

# Heurística (estimación al destino Bosa)
heuristica = {
    "San Mateo": 7,
    "León XIII": 5,
    "Terreros": 3,
    "Portal del Sur": 2,
    "Bosa": 0
}

# Algoritmo A*
def astar(inicio, destino):
    cola = []
    heapq.heappush(cola, (0, inicio))

    costos = {inicio: 0}
    padres = {inicio: None}

    while cola:
        (costo_actual, nodo) = heapq.heappop(cola)

        if nodo == destino:
            break

        for vecino, costo in grafo[nodo].items():
            nuevo_costo = costos[nodo] + costo

            if vecino not in costos or nuevo_costo < costos[vecino]:
                costos[vecino] = nuevo_costo
                prioridad = nuevo_costo + heuristica[vecino]
                heapq.heappush(cola, (prioridad, vecino))
                padres[vecino] = nodo

    # Reconstruir ruta
    ruta = []
    nodo = destino

    while nodo is not None:
        ruta.append(nodo)
        nodo = padres.get(nodo)

    ruta.reverse()

    if ruta[0] == inicio:
        return ruta, costos[destino]
    else:
        return None, None

# ============================================
# PROGRAMA PRINCIPAL
# ============================================

print("=== SISTEMA INTELIGENTE A* - TRANSMILENIO SOACHA ===\n")

# Mostrar estaciones
print("Estaciones disponibles:")
for estacion in grafo:
    print("-", estacion)

# Entrada del usuario
inicio = input("\nIngrese estación de inicio: ")
destino = input("Ingrese estación de destino: ")

# Ejecutar A*
ruta, costo = astar(inicio, destino)

# Mostrar resultado
print("\n=== RESULTADO ===")

if ruta:
    print("Ruta encontrada:", " -> ".join(ruta))
    print("Costo total:", costo)
    print("Número de estaciones:", len(ruta))
else:
    print("No se encontró una ruta.")