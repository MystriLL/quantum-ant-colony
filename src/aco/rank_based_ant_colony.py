import math
import random
import numpy as np
from graph.node import Node
from problems.problem import ProblemInstance
from problems.solution import Solution

class RankBasedAntColonyAlgorithm:
    def __init__(self, problem: ProblemInstance, alpha: float = 1.0, beta: float = 1.5,
                 evaporation_rate: float = 0.5, pheromone_constant: int = 3,
                 rank_mu: int = 5, seed: int | None = None):
        self.problem = problem.clone()
        self.alpha = alpha
        self.beta = beta
        self.evaporation_rate = evaporation_rate
        self.pheromone_constant = pheromone_constant
        self.rank_mu = rank_mu
        self.is_minimization = self.problem.is_minimization()
        self._best_so_far: Solution | None = None
        if seed is not None:
            random.seed(seed)
            np.random.seed(seed)
        self.iteration_history : list[Solution] = []

    def run(self, num_ants: int, num_iterations: int):
        # Initialize best_so_far with a single starting ant
        self._best_so_far = self._process_single_ant_solution(self.problem, self.problem.start_node)

        ant_distribution = self._distribute_ants(self.problem.graph.nodes, num_ants)
        for i in range(num_iterations):
            iteration_best = self._process_iteration(self.problem, num_ants, ant_distribution)

            if iteration_best.better_than(self._best_so_far):
                self._best_so_far = iteration_best
                print(f"New best solution in iteration {i}. Score: {self._best_so_far.score:.2f}")

        return self._best_so_far, self.iteration_history

    def _process_iteration(self, problem: ProblemInstance, num_ants: int,
                           ant_distribution: list[Node]) -> Solution:
        all_solutions: list[Solution] = []
        for ant in range(num_ants):
            ant_solution = self._process_single_ant_solution(problem, ant_distribution[ant])
            all_solutions.append(ant_solution)

        # parowanie
        for edge in problem.graph.edges.values():
            edge.pheromone *= self.evaporation_rate
            edge.pheromone = max(edge.pheromone, 0.01)

        # sortowanie rozwiązań wg jakości
        all_solutions.sort(key=type(all_solutions[0]).sort_key())
        iter_best = all_solutions[0]
        iter_worst = all_solutions[-1]
        best_score = iter_best.score
        worst_score = iter_worst.score

        # RAS: depozyt od najlepszych rank_mu mrówek z iteracji z wagami malejącymi
        mu = min(self.rank_mu, len(all_solutions))
        top_mu = all_solutions[:mu]
        for r, s in enumerate(top_mu, start=1):
            # w_r = mu - r + 1  (najlepsza ma wagę mu, ostatnia z top_mu ma wagę 1)
            weight = mu - r + 1
            base_amount = self._compute_pheromone_amount(s.score, best_score, worst_score, self.is_minimization)
            pheromone_amount = weight * base_amount
            for i in range(len(s.route) - 1):
                edge = problem.graph.get_edge(s.route[i], s.route[i + 1])
                edge.pheromone += pheromone_amount

        # dodatkowe wzmocnienie rozwiązania best-so-far (globalnie najlepsze)
        if self._best_so_far is not None:
            s = self._best_so_far
            base_amount = self._compute_pheromone_amount(s.score, best_score, worst_score, self.is_minimization)
            boosted = self.rank_mu * base_amount
            for i in range(len(s.route) - 1):
                edge = problem.graph.get_edge(s.route[i], s.route[i + 1])
                edge.pheromone += boosted
                
        self.iteration_history.append(iter_best)
        return iter_best

    def _process_single_ant_solution(self, problem: ProblemInstance, start_node: Node) -> Solution:
        unvisited_nodes = problem.graph.nodes[:]
        route = []
        current_node = start_node
        unvisited_nodes.remove(start_node)
        route.append(start_node)
                
        while(len(unvisited_nodes) > 0):
            candidates = [n for n in unvisited_nodes if problem.is_valid_move(route, n)]
            if not candidates:
                break
            next_node = self._find_next_node(current_node, candidates, problem)
            current_node = next_node
            unvisited_nodes.remove(current_node)
            route.append(current_node)
        
        if problem.should_return_to_start():
            route.append(start_node)
        score = problem.evaluate_solution(route)
        return problem.make_solution(route, score)

    def _compute_pheromone_amount(self, score: float, best: float, worst: float, is_min: bool) -> float:
        # Retain your scaling (only later multiplied by rank weight)
        epsilon = 1e-6
        if is_min:
            return self.pheromone_constant * (worst - score + epsilon) / (worst + epsilon)
        else:
            return self.pheromone_constant * (score - worst + epsilon) / (best + epsilon)

    def _distribute_ants(self, nodes: list[Node], num_ants: int) -> list[Node]:
        num_nodes = len(nodes) - 1
        ants_per_node = math.floor(num_ants / num_nodes)
        remainder_ants = num_ants % num_nodes

        ant_distribution: list[Node] = []
        for i, node in enumerate(nodes[1:]):
            num_ants_in_node = ants_per_node + (1 if i < remainder_ants else 0)
            ant_distribution.extend([node] * num_ants_in_node)

        ant_distribution.sort(key=lambda node: node.id)
        return ant_distribution

    def _find_next_node(self, current_node: Node, unvisited_nodes : list[Node], problem : ProblemInstance) -> Node:
            probabilities = np.zeros(len(unvisited_nodes)) 
            for i, unvisited_node in enumerate(unvisited_nodes):
                edge = problem.graph.get_edge(current_node, unvisited_node)
                probabilities[i] = edge.pheromone ** self.alpha * edge.heuristic ** self.beta
                
            total = np.sum(probabilities)
            if total == 0.0:
                probabilities = np.ones(len(probabilities)) / len(probabilities)
            else:
                probabilities /= total
            
            return np.random.choice(unvisited_nodes, p=probabilities)

