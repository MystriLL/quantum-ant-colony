from dataclasses import dataclass

@dataclass
class QacoKnapsackItem:
    weight: int
    value: int
    index: int