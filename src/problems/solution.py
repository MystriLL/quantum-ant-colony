from abc import ABC, abstractmethod
from typing import List
from graph.node import Node


class Solution(ABC):
    def __init__(self, route: List[Node], score: float):
        self.route = route
        self.score = score

    def __repr__(self):
        ids = [str(node.id) for node in self.route]
        return f"Solution(score={self.score:.2f}, [{', '.join(ids)}])"

    @abstractmethod
    def better_than(self, other: "Solution") -> bool:
        """Returns True if this solution is better than the other."""
        pass
    
    @abstractmethod
    def sort_key(cls):
        """Returns a key function for sorting solutions."""
        pass

