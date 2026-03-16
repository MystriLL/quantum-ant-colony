from typing import Generic
from generics import TNode

class Edge(Generic[TNode]):
    def __init__(self, from_node: TNode, to_node: TNode, pheromone: float, heuristic: float, cost: float = 0):
        self.from_node = from_node
        self.to_node = to_node
        self.pheromone = pheromone
        self.heuristic = heuristic
        self.cost = cost