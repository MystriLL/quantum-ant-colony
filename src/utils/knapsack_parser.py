from typing import List, Tuple
from graph.node import KnapsackNode
from quantum.qaco_knapsack_item import QacoKnapsackItem


def parse_knapsack_file(file_path: str) -> tuple[list[KnapsackNode], int]:
    nodes = []
    with open(file_path, 'r') as f:
        first_line = f.readline()
        _, capacity = map(int, first_line.strip().split())

        for i, line in enumerate(f):
            parts = line.strip().split()
            if len(parts) != 2:
                continue
            value, weight = map(int, parts)
            nodes.append(KnapsackNode(id=i, value=value, weight=weight))

    return nodes, capacity

def parse_qaco_knapsack_file(file_path: str) -> Tuple[List[QacoKnapsackItem], int]:
    items: List[QacoKnapsackItem] = []
    with open(file_path, "r", encoding="utf-8") as f:
        first_line = f.readline().strip()
        num_items, capacity = map(int, first_line.split())
        for i, line in enumerate(f):
            parts = line.strip().split()
            if len(parts) != 2:
                continue
            weight, value = map(int, parts)
            items.append(QacoKnapsackItem(weight=weight, value=value, index=i))
    return items, capacity
