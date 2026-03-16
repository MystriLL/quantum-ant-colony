class Node:
    def __init__(self, id: int):
        self.id = id
        
class TSPNode(Node):
    def __init__(self, id: int, x:float, y:float):
        super().__init__(id)
        self.x = x
        self.y = y
        
    def distance_to(self, other: 'TSPNode') -> float:
        return ((self.x - other.x)**2 + (self.y - other.y)**2)**0.5
        
class KnapsackNode(Node):
    def __init__(self, id: int, value: int, weight: int):
        super().__init__(id)
        self.value = value
        self.weight = weight

    def value_density(self) -> float:
        return self.value / self.weight if self.weight != 0 else 0.0

    def __repr__(self):
        return f"KnapsackNode(id={self.id}, value={self.value}, weight={self.weight})"
