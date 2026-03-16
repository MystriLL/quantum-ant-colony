# Hybrid Classical and Quantum Ant Colony Optimization for Knapsack

This repository contains the code and experiment scripts used to study classical and quantum-inspired Ant Colony Optimization (ACO) algorithms for the 0/1 knapsack problem.

## Authors
Jakub Borek (ORCID: 0009-0000-3409-0751)

The code base provides:
- **Classical ACO implementations** for the 0/1 knapsack problem (including a rank-based variant),
- **Quantum Ant Colony (QACO) for 0/1 knapsack**, following the algorithm of Garcia de Andoin et al. (2022),
- Reproducible **Jupyter notebooks** and CSV logs for all experiments reported in the accompanying scientific article.

If you use this code in academic work, please cite the associated paper (see the *Citation* section).

---

## Repository Structure

- `src/`
  - `aco/`
    - `ant_colony.py` – baseline Ant Colony Optimization for generic graph problems (used here for knapsack),
    - `rank_based_ant_colony.py` – rank-based ACO variant where the best-ranked ants deposit more pheromone.
  - `problems/`
    - `problem.py`, `solution.py` – abstract interfaces for optimization problems and solutions,
    - `knapsack_problem.py`, `knapsack_solution.py` – 0/1 knapsack-specific problem and solution classes.
  - `graph/`
    - Lightweight graph, node, and edge representations used by the ACO solvers.
  - `utils/`
    - `knapsack_parser.py` – parser for standard knapsack benchmark instances,
    - `distance_metrics.py` – helper utilities for validation and analysis.
  - `data/`
    - `knapsack/` – knapsack instances used in experiments.
  - `quantum/`
    - `qaco_knapsack_item.py`, `qaco_knapsack.py` – data structures and QACO implementation for 0/1 knapsack,
    - `common/common.py` – shared helpers (e.g. tour length and repair heuristics, some of which are generic),
  - `main.py` – example entry points for running the classical ACO algorithms (commented templates, currently tailored to knapsack).

- `notebooks/`
  - `knapsack_analysis.ipynb` – grid-search, heatmaps and convergence plots for classical ACO on knapsack,
  - `qaco_knapsack_comparison.ipynb` – comparison between classical ACO and QACO on knapsack instances.

- `results/`
  - CSV files with logged experimental results for all parameter grids on knapsack (e.g. `aco_knapsack_experiments.csv`, `aco_knapsack_experiments_500.csv`, `qaco_knapsack_20_878.csv`).
  - These files are directly consumed by the analysis notebooks.

---

## Algorithms

### Classical Ant Colony Optimization

The classical ACO implementations follow the standard colony metaphor:
- Ants stochastically construct solutions by moving on a problem graph,
- Edges are weighted by pheromone and heuristic information, controlled by parameters α (pheromone importance) and β (heuristic importance),
- After each iteration pheromone values evaporate and are reinforced along good solutions.

Variants implemented:
- **Baseline ACO** (`AntColonyAlgorithm`): standard pheromone update based on solution quality.
- **Rank-based ACO** (`RankBasedAntColonyAlgorithm`): only the best-ranked ants deposit pheromone, with linearly decreasing weights.

These solvers operate on the shared `ProblemInstance` / `Solution` abstraction, and in this repository are instantiated for the 0/1 knapsack problem.

### Quantum Ant Colony for Knapsack (QACO)

The QACO implementation in `quantum/qaco_knapsack.py` targets the 0/1 knapsack problem:
- Each item is represented by a single qubit; pheromones are encoded as rotation angles for RY gates.
- A constrained quantum circuit implements both exploitation (following pheromones) and exploration via controlled operations.
- Measured bitstrings are mapped to candidate knapsack solutions; invalid solutions are repaired greedily.
- Pheromone angles are updated according to whether the new solution improves over the best-so-far.

The implementation is based on:

> Garcia de Andoin, J., et al. (2022). "Constrained Quantum Ant Colony Optimization for the 0/1 Knapsack Problem." *Quantum Machine Intelligence*. DOI: 10.1007/s42484-022-00065-1.

The notebook `qaco_knapsack_comparison.ipynb` compares classical ACO and QACO on benchmark knapsack instances.

---

## Installation

1. **Clone the repository**

```bash
git clone https://github.com/<your-org-or-user>/<your-repo>.git
cd <your-repo>
```

2. **Create and activate a virtual environment (recommended)**

```bash
python -m venv .venv
source .venv/bin/activate     # on Linux/macOS
# or
.venv\\Scripts\\activate      # on Windows
```

3. **Install dependencies**

The project relies on the scientific Python stack and the Qiskit optimization ecosystem. A minimal set of packages is:

```bash
pip install numpy pandas matplotlib seaborn networkx
pip install qiskit qiskit-aer qiskit-algorithms qiskit-optimization
pip install scikit-optimize attrs
```

Depending on your environment, you may also need Jupyter for running the notebooks:

```bash
pip install jupyterlab
```

> Note: For reproducible quantum results, ensure that the versions of Qiskit packages match those used in the article. If needed, pin exact versions in a `requirements.txt` specific to your environment.

---

## Running Classical ACO Experiments

### 1. Knapsack grid search and analysis

The main classical knapsack experiments are driven from the notebook `notebooks/knapsack_analysis.ipynb`:
- **Cell 1–3**: configure parameter grids (ρ, α, β, random seeds) and paths,
- **Cell 4**: run ACO on the 500-item knapsack instance and save results to `results/aco_knapsack_experiments_500.csv`,
- **Subsequent cells**: load the CSV, compute convergence statistics, and generate heatmaps and convergence plots.

To reproduce:
1. Start Jupyter (e.g. `jupyter lab`).
2. Open `notebooks/knapsack_analysis.ipynb`.
3. Run all cells in order.

### 2. Rank-based ACO for knapsack

The final notebook cell uses `RankBasedAntColonyAlgorithm` to run rank-based ACO on a 200-item knapsack instance and logs results to `results/aco_knapsack_experiments_200_rank.csv`.

## Running Quantum Experiments

### Quantum Ant Colony for Knapsack (QACO)

The QACO experiments are organized in:
- `src/quantum/qaco_knapsack.py` – main implementation (`QACO_Knapsack`, `ConstrainedQACOResult` and helpers),
- `notebooks/quantum_aco.ipynb` and `notebooks/qaco_knapsack_comparison.ipynb` – scripts comparing QACO with classical ACO on benchmark knapsack instances from `src/data/knapsack/`.

To run a small QACO example directly from Python (pseudo-code):

```python
from quantum.qaco_knapsack_item import QacoKnapsackItem
from quantum.qaco_knapsack import QACO_Knapsack

items = [
    QacoKnapsackItem(weight=10, value=60, index=0),
    QacoKnapsackItem(weight=20, value=100, index=1),
    # ...
]
capacity = 50

qaco = QACO_Knapsack(items=items, capacity=capacity, exploration_param_initial=0.13)
result = qaco.solve(verbose=True)
print("Best value:", result.best_value)
print("Best solution (item indices):", result.best_solution)
```

For full experimental runs and plots, use the provided notebooks and CSVs instead of writing custom scripts.

---

## Reproducibility and Randomness

- Classical ACO classes accept a `seed` parameter to ensure deterministic behavior across runs.
- Quantum algorithms also set NumPy and Python seeds, but due to hardware and simulator differences, small numerical differences may still appear between environments.
- The notebooks explicitly log seeds and key hyperparameters alongside results, allowing exact replication of parameter grids.

When reproducing the figures from the article, prefer running the notebooks against the provided CSVs in `results/` to isolate algorithmic behavior from minor environmental differences.

---

## Using This Code in Your Own Work

You can reuse the problem abstractions and solvers in your own projects by importing from `src` (as the notebooks do, via `sys.path.append(os.path.abspath(os.path.join("..", "src")))`). Examples:

- Classical knapsack with ACO:

```python
from aco.ant_colony import AntColonyAlgorithm
from problems.knapsack_problem import KnapsackProblem
from utils.knapsack_parser import parse_knapsack_file

items, capacity = parse_knapsack_file("src/data/knapsack/knapPI_1_200_1000_1")
problem = KnapsackProblem(items, capacity)
aco = AntColonyAlgorithm(problem, alpha=1.0, beta=2.0, evaporation_rate=0.5, pheromone_constant=1)
best_solution, history = aco.run(num_ants=20, num_iterations=50)
print("Best score:", best_solution.score)
```

## Citation

If this repository or its results are useful for your research, please cite the corresponding article. 

```bibtex
TODO
```
In addition, when you refer specifically to the QACO method, please also cite:

```bibtex
@article{garciadeandoin2022qaco,
  title   = {Constrained Quantum Ant Colony Optimization for the 0/1 Knapsack Problem},
  author  = {Garcia de Andoin, J. and others},
  journal = {Quantum Machine Intelligence},
  year    = {2022},
  doi     = {10.1007/s42484-022-00065-1}
}
```

---

## License

This project is licensed under the MIT License. See the `LICENSE` file for full license text and terms.