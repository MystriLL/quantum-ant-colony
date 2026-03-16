from generics.tnode import TNode
from graph.edge import Edge
from graph.graph import Graph
from graph.node import KnapsackNode, Node
from problems.knapsack_solution import KnapsackSolution
from problems.problem import ProblemInstance
from problems.solution import Solution


class KnapsackProblem(ProblemInstance):
    def __init__(self, items: list[KnapsackNode], capacity: float):
        self.items = items
        self.capacity = capacity
        self.start_node = KnapsackNode(id=-1, value=0, weight=0)
        graph = self._build_graph()
        super().__init__(self.start_node, graph)

    def evaluate_solution(self, path: list[KnapsackNode]) -> float:
        total_value = 0.0
        total_weight = 0.0
        for item in path:
            total_value += item.value 
            total_weight += item.weight
        return total_value if total_weight <= self.capacity else 0.0

    def clone(self) -> "KnapsackProblem":
        return KnapsackProblem(list(self.items), self.capacity)
    
    def is_valid_move(self, partial_path: list[KnapsackNode], candidate: KnapsackNode) -> bool:
        total_weight = sum(n.weight for n in partial_path if n.id >= 0)
        if candidate.id < 0:
            return False
        return total_weight + candidate.weight <= self.capacity
    
    def _build_graph(self) -> Graph[KnapsackNode]:
        nodes = [self.start_node] + self.items
        graph = Graph(nodes)

        for to_node in self.items:
            edge = Edge(self.start_node, to_node, pheromone=1.0, heuristic=to_node.value_density())
            graph.add_edge(edge)

        for i in range(len(self.items)):
            from_node = self.items[i]
            for j in range(len(self.items)):
                to_node = self.items[j]
                edge = Edge(from_node, to_node, pheromone=1.0, heuristic=to_node.value_density())
                graph.add_edge(edge)

        return graph
    
    def sort_key(cls):
        return lambda solution: -solution.score
    
    def is_minimization(self) -> bool:
        """Returns True if the problem is a maximization problem."""
        return False
    
    def should_return_to_start(self) -> bool:
        """Returns True if the problem does not require a return to the start node."""
        return False
    
    def single_source_start(self) -> bool:
        """Returns True if the problem has a single source start node."""
        return True
    
    def make_solution(self, route: list[Node], score: float) -> Solution:
        return KnapsackSolution(route, score)