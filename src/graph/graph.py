from generics import TNode
from typing import Generic, List, Dict, Tuple
from graph.edge import Edge

class Graph(Generic[TNode]):
    def __init__(self, nodes: List[TNode]):
        self.nodes: List[TNode] = nodes
        self.edges: Dict[Tuple[int, int], Edge[TNode]] = {}

    def add_edge(self, edge: Edge[TNode]):
        key = (edge.from_node.id, edge.to_node.id)
        self.edges[key] = edge

    def get_edge(self, from_node: TNode, to_node: TNode) -> Edge[TNode]:
        return self.edges[(from_node.id, to_node.id)]

    def get_edge_heuristic(self, from_node: TNode, to_node: TNode) -> float:
        return self.get_edge(from_node, to_node).heuristic

    def get_neighbors(self, node: TNode) -> List[TNode]:
        return [edge.to_node for (frm, _), edge in self.edges.items() if frm == node.id]
