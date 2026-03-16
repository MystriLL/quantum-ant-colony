import itertools
from typing import Iterable, List
from matplotlib.pylab import ndarray
import numpy as np
import networkx as nx


def build_weighted_graph(distance_matrix :ndarray[np.float64], pheromone_matrix: ndarray[np.float64], alpha: float, beta: float, bias_lambda: float) -> nx.Graph:
    """
    Buduje graf ważony na podstawie macierzy odległości oraz poziomów feromonów.
    Wagi krawędzi są modyfikowane przy użyciu biasu wyznaczonego na podstawie
    poziomu feromonów oraz informacji heurystycznej, naśladując zachowanie ACO.

    Parametry:
    - distance_matrix: 2D tablica numpy reprezentująca macierz odległości między węzłami.
    - pheromone_matrix: 2D tablica numpy reprezentująca poziomy feromonów między węzłami.
    - alpha: wykładnik wpływu feromonów.
    - beta: wykładnik wpływu odległości.
    - bias_lambda: współczynnik skalujący siłę biasu; wyższe wartości zwiększają wpływ feromonów i heurystyki na koszty krawędzi.

    Zwraca:
    - Nieskierowany graf NetworkX z n węzłami, którego krawędzie mają wagi
      obliczone na podstawie zmodyfikowanych kosztów.
    """
    
    eps = 1e-10  # Small value to prevent division by zero
    n: int = distance_matrix.shape[0]
    heuristic: ndarray[np.float64] = 1.0 / (distance_matrix + eps)
    bias: ndarray[np.float64] = (pheromone_matrix ** alpha) * (heuristic ** beta)
        
    # Calculate edge weights considering bias
    weights : ndarray[np.float64] = distance_matrix - bias_lambda * bias
    
    # Ensure weights are positive
    weights = weights - weights.min() + eps  
    
    # Create graph
    graph = nx.Graph()
    graph.add_nodes_from(range(n))
    for i in range(n):
        for j in range(i + 1, n):
            graph.add_edge(i, j, weight=weights[i, j])
    
    return graph
  
  
def is_valid_tsp_solution(route: List[int], n_cities: int) -> bool:
    """
    Sprawdza, czy podana trasa jest poprawnym rozwiązaniem TSP.
    
    Args:
        route: Lista miast w kolejności odwiedzin
        n_cities: Całkowita liczba miast

    Returns:
        True jeśli trasa jest poprawna, False w przeciwnym razie
    """
    if not all(isinstance(x, (int, np.integer)) for x in route):
        return False
    
    if len(route) != n_cities:
        return False
    
    # Checks if all cities are visited exactly once
    return set(route) == set(range(n_cities)) and len(set(route)) == n_cities
  
def _clean_candidates(route: Iterable, n: int) -> List[int]:
    seen = set()
    cleaned = []

    def emit(v):
        vi = int(v)
        if 0 <= vi < n and vi not in seen:
            seen.add(vi)
            cleaned.append(vi)

    for item in route:
        if isinstance(item, (int, np.integer)):
            emit(item)
        elif isinstance(item, (list, tuple, np.ndarray)):
            for sub in item:
                if isinstance(sub, (int, np.integer)):
                    emit(sub)

    return cleaned
  
def repair_invalid_solution_greedy(route: List[int], distance_matrix: np.ndarray) -> List[int]:
    """
    Naprawia niepoprawne rozwiązanie za pomocą zachłannej heurystyki najbliższego sąsiada.

    Args:
        route: Niepoprawna trasa (może zawierać duplikaty, brakujące miasta)
        distance_matrix: Macierz odległości

    Returns:
        Poprawna trasa TSP
    """
    n_cities = distance_matrix.shape[0]
    
    cleaned = _clean_candidates(route, n_cities)

    # choose start
    start_city = cleaned[0]
    
    visited = set([start_city])
    repaired_route = [start_city]
    current_city = start_city
    
    for city in cleaned[1:]:
        if city not in visited:
            repaired_route.append(city)
            visited.add(city)
            current_city = city
            
    while len(visited) < n_cities:
        unvisited = [city for city in range(n_cities) if city not in visited]
        distances_to_unvisited = distance_matrix[current_city, unvisited]
        nearest_city = unvisited[int(np.argmin(distances_to_unvisited))]
        repaired_route.append(nearest_city)
        visited.add(nearest_city)
        current_city = nearest_city
    
    return repaired_route
  

def tour_length(tour: list[int], distance_matrix: np.ndarray) -> float:
    """
    Oblicza długość trasy w grafie na podstawie wag krawędzi.

    Parameters:
    - graph: Graf NetworkX z wagami krawędzi.
    - tour: Lista indeksów węzłów reprezentująca trasę.

    Returns:
    - Całkowita długość (koszt) trasy.
    """
    total_length = 0.0
    num_nodes = len(tour)
    
    for i in range(num_nodes):
        from_node = tour[i]
        to_node = tour[(i + 1) % num_nodes]  # Ensures return to the starting point
        total_length += distance_matrix[from_node, to_node]
    
    return total_length
  
def random_initial_point(num_params: int, rng: np.random.Generator) -> ndarray[np.float64]:
    """
    Przygotowuje losowy punkt startowy dla parametrów QAOA. Gamma i beta są kątami z zakresu [0, 2*pi].
    """
    return rng.uniform(0.0, 2.0 * np.pi, size=(num_params,)).astype(np.float64)


def tsp_bruteforce(D: np.ndarray, start: int = 0, cycle: bool = True):
    n = D.shape[0]
    assert D.shape[0] == D.shape[1], "Macierz D musi być kwadratowa"
    nodes = [i for i in range(n) if i != start]

    best_cost = float('inf')
    best_route = None

    for perm in itertools.permutations(nodes):
        route = [start] + list(perm)
        if cycle:
            route.append(start)

        # policz koszt trasy
        cost = sum(D[route[i], route[i+1]] for i in range(len(route)-1))

        if cost < best_cost:
            best_cost = cost
            best_route = route

    return best_route, best_cost