from problems.solution import Solution

class KnapsackSolution(Solution):
    def better_than(self, other: "Solution") -> bool:
        return self.score > other.score

    @classmethod
    def sort_key(cls):
        return lambda s: -s.score
