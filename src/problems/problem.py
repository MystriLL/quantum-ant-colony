from abc import ABC, abstractmethod
from typing import Generic
from generics import TNode
from graph.graph import Graph
from graph.node import Node
from problems.solution import Solution

class ProblemInstance(ABC, Generic[TNode]):
    
    def __init__(self, start_node: TNode, graph: Graph):
        self.graph = graph
        self.start_node = start_node
        self.size = len(graph.nodes)
    
    @abstractmethod
    def evaluate_solution(self, path: list[TNode]) -> float:
        pass
    
    @abstractmethod
    def clone(self) -> "ProblemInstance":
        pass

    @abstractmethod
    def is_valid_move(self, partial_path: list[TNode], candidate: TNode) -> bool:
        pass
    
    @abstractmethod
    def make_solution(self, route: list[Node], score: float) -> Solution:
        pass
    
    @abstractmethod
    def is_minimization(self) -> bool:
        """Returns True if the problem is a minimization problem."""
        pass
    
    @abstractmethod
    def should_return_to_start(self) -> bool:
        """Returns True if the problem requires the tour to return to the start node."""
        pass
    
    def single_source_start(self) -> bool:
        """Returns True if the problem has a single source start node."""
        pass
