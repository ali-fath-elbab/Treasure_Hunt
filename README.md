<<<<<<< HEAD
# Treasure Hunt Grid World — Search & Optimization Algorithms

An artificial intelligence grid world benchmark featuring **uninformed search**, **heuristic (informed) search**, and **local search / evolutionary algorithms** with comparative empirical benchmarking and live Pygame visualization.

---

## 1. Problem Formulation

- **Environment**: A deterministic 40x40 grid world (1,600 total cells, 1,101 walkable cells, 499 walls).
- **Start State**: Cell $(0, 0)$ designated as `P`.
- **Goal State**: Cell $(39, 39)$ designated as `E`.
- **Transitions**: 4-connected cardinal movements: `UP`, `DOWN`, `LEFT`, `RIGHT`.
- **Terrain Step Costs**:
  - Empty Floor (`.`): $1$
  - Sand (`S`): $3$
  - Mud (`M`): $5$
  - Wall (`#`): Impassable

---

## 2. Implemented Search Algorithms

### A. Uninformed Search (`uninformed.py`)
1. **Breadth-First Search (BFS)**
   - Queue (FIFO) frontier.
   - Guaranteed step-optimal on unweighted unit steps.
2. **Depth-First Search (DFS)**
   - Stack (LIFO) frontier with cycle detection.
   - Memory-light on tree structures, but non-optimal and explores deep corridors first.
3. **Uniform-Cost Search (UCS)**
   - Priority queue ordered by cumulative path cost $g(n)$.
   - Strictly cost-optimal for non-negative step costs.
4. **Iterative Deepening Search (IDS)**
   - Successive depth-limited DFS passes.
   - Step-optimal with low memory footprint $O(bd)$.

### B. Heuristic (Informed) Search (`informed.py`)
1. **Heuristic Evaluation**:
   - **Manhattan Distance**: $h(n) = |r_n - r_{goal}| + |c_n - c_{goal}|$.
     - **Admissibility**: Because minimum step cost is $1$, $h(n) \le h^*(n)$ (never overestimates).
     - **Consistency (Monotonicity)**: Adjacent steps change Manhattan distance by at most $1$, so $h(n) \le c(n, n') + h(n')$.
   - **Euclidean Distance**: $h(n) = \sqrt{(r_n - r_{goal})^2 + (c_n - c_{goal})^2}$.
2. **Greedy Best-First Search (GBFS)**
   - Frontier prioritized purely by heuristic $f(n) = h(n)$.
   - Drastically prunes search space, rapidly finding a path toward the exit.
3. **A\* Search**
   - Frontier prioritized by total estimated cost: $f(n) = g(n) + h(n)$.
   - With admissible and consistent heuristics, guarantees **strictly optimal path cost** while pruning unpromising branches.

### C. Local Search & Evolutionary Optimization (`local_search.py`)
1. **Hill Climbing (Steepest Descent with Random Restarts)**
   - Greedily transitions to the neighbor with lowest $h(n)$.
   - Demonstrates the classic **local minimum / plateau** trap on pure greedy descent, and escapes using **Random Restarts** with stochastic tie-breaking.
2. **Simulated Annealing (SA)**
   - Escapes local minima by accepting downhill transitions probabilistically via the Boltzmann criterion:
     $$P(\text{accept}) = \exp\left(-\frac{\Delta E}{T}\right)$$
   - Uses geometric temperature cooling: $T \leftarrow \max(T_{min}, T \times \alpha)$.
   - Applies loop pruning to extract a direct path.
3. **Genetic Algorithm (GA)**
   - **Chromosome Representation**: An action sequence of directions `['UP', 'DOWN', 'LEFT', 'RIGHT']`.
   - **Fitness Function**: Rewards goal arrival, proximity to exit $(1 / (1 + d))$, and penalizes path cost and wall bumps.
   - **Operators**: Tournament selection, 1-point crossover, random mutation, and elitism.

---

## 3. Empirical Comparison & Benchmark Results

Run on the standard 40x40 deterministic Treasure Hunt map:

| Algorithm | Category | Found | Steps | Path Cost | Nodes Generated | Nodes Expanded | Max Frontier / Pop | Time (ms) | Optimality Guarantee |
|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---|
| **BFS** | Uninformed | True | 78 | 102 | 3,163 | 1,101 | 38 | ~3.1 ms | Optimal step count |
| **DFS** | Uninformed | True | 386 | 516 | 1,602 | 557 | 364 | ~1.5 ms | None |
| **UCS** | Uninformed | True | 80 | **88** | 3,163 | 1,101 | 46 | ~4.8 ms | **Cost-optimal** |
| **IDS** | Uninformed | True | 78 | 102 | 916,254 | 332,916 | 72 | ~1,090 ms | Optimal step count |
| **Greedy Best-First** | Heuristic | True | 78 | 102 | **242** | **88** | 68 | **~0.39 ms** | None (heuristic trade-off) |
| **A\*** | Heuristic | True | 80 | **88** | 2,972 | 1,028 | 201 | ~4.6 ms | **Cost-optimal** |
| **Hill Climbing** | Local Search | True | 78 | 102 | 1,164 | 393 | 1 | ~1.7 ms | Local optimum / restart |
| **Simulated Annealing** | Local Search | True | 142 | 186 | 4,856 | 1,594 | 1 | ~5.7 ms | Asymptotic global optimum |
| **Genetic Algorithm** | Local Search | True | 82 | 106 | 296 | 5 gen | 60 | ~53 ms | Population heuristic |

---

## 4. Key Takeaways & Theoretical Analysis

1. **Cost Optimality**:
   - Both **UCS** and **A\*** achieve the minimum possible weighted path cost (**88**), proving the theoretical optimality guarantees of A* when paired with an admissible and consistent heuristic.
2. **Search Effort**:
   - **Greedy Best-First Search** expands only **88 nodes** (a 92% reduction compared to BFS/UCS with 1,101 expanded nodes) and finishes in under 0.4 ms.
3. **Local Search Trade-offs**:
   - **Deterministic Hill Climbing** gets trapped at local minima due to dead-end wall configurations, highlighting the necessity of **Random Restarts** or **Stochastic Tie-Breaking**.
   - **Simulated Annealing** successfully climbs out of traps through temperature-controlled stochastic exploration.
   - **Genetic Algorithm** explores global path candidate topologies simultaneously, converging in just a few generations.

---

## 5. How to Run

### Command-Line Benchmark & Plot Generation
```bash
python main.py
```
Outputs generated in `./results/`:
- `results/all_algorithms_metrics.csv` — Full quantitative comparison table, including both heuristic configurations.
- `results/explored_paths.png` — Subplot grid showing explored state heatmaps and solution paths.
- `results/metrics_comparison.png` — 2x2 comparison bar charts across cost, search effort, memory, and runtime.

### Interactive Pygame Visualizer Dashboard
```bash
python Game.py
```
- Select any of the 9 search algorithms.
- Click **Play**, **Pause**, or **Reset**.
- Adjust exploration playback speed dynamically using `+` and `-` buttons or `UP`/`DOWN` arrow keys.

## Phase II additions

- `main.py` runs Greedy Best-First Search and A* with both Manhattan and Euclidean distance. Both are admissible and consistent here because a cardinal move costs at least 1; Manhattan is generally more informative on this 4-connected grid.
- Hill Climbing uses up to 50 random restarts and 1,000 steps per restart. Simulated Annealing uses `T0=30`, `alpha=0.9992`, `Tmin=0.0001`, and 20,000 steps. The Genetic Algorithm uses a population of 60, up to 120 generations, chromosome length 140, tournament selection, one-point crossover, elitism, and mutation rate 0.20.
- The benchmark separately performs ten fixed-seed (`0` through `9`) trials for every local-search method. `results/local_search_trials.csv` stores each run and `results/local_search_summary.csv` reports success rate plus the best, average, and worst successful costs; failed runs are excluded from cost aggregates.
- `results/local_search_convergence.png` shows best-so-far heuristic value for Hill Climbing and Simulated Annealing, and best fitness for the Genetic Algorithm (representative fixed seed `42`). `results/nine_algorithm_comparison.csv` contains the required one-row-per-algorithm comparison of runtime, memory proxy, cost, completeness, optimality, and correctly labelled search effort. The Manhattan Greedy/A* configurations are the comparison baseline; the Euclidean runs remain in `all_algorithms_metrics.csv`.
- `phase1_metrics.csv` is retained as the historical Phase I snapshot and is not overwritten by the Phase II benchmark.

## Minimax bonus

`Game.py` retains its existing Minimax/Alpha-Beta GUI option. The player maximizes proximity to the exit while separation from the guardian is rewarded; the guardian minimizes the same score. Terminal capture and exit checks occur before depth evaluation, and Alpha-Beta pruning is applied without changing the existing controls or playback.
=======
# CSAI 301: Treasure Hunt Grid World — Search & Optimization

A modular Python implementation and empirical benchmark suite evaluating classical **Uninformed Search**, **Informed Heuristic Search**, and **Trajectory-Based Local Search** algorithms on a deterministic $40 \times 40$ weighted grid-world environment.

---

## 📋 Overview

The **Treasure Hunt Problem** models an autonomous agent navigating a fully observable, deterministic $40 \times 40$ lattice ($1,600$ total cells; $1,101$ reachable walkable states) from start position `P = (0, 0)` to exit cell `E = (39, 39)`. The environment combines structural wall partitions with heterogeneous terrain penalties (Grass, Sand, and Mud), creating an explicit trade-off between **minimum-step paths** and **minimum-cost paths**.

### Key Capabilities
* **Deterministic Environment (`problem.py`)**: Reproducible $40 \times 40$ chamber lattice with fixed terrain generation and exact state-space statistics.
* **From-Scratch Search Engines (`uninformed.py`)**: Instrumented implementations of **BFS**, **DFS**, **UCS**, and **IDS** tracking path steps, weighted path cost, generated/expanded nodes, peak frontier memory, execution time, and cell visitation heatmaps.
* **Automated Benchmarking & Visualization (`main.py`, `visualizer.py`)**: Exports quantitative metrics to CSV and generates high-resolution spatial trajectory maps and log-scale performance comparisons.
* **Heuristic & Local Search Framework**: Formalized admissible Manhattan ($h_1$) and terrain/gate-aware ($h_2, h_3$) heuristics alongside path-space Hill-Climbing and Simulated Annealing setups.

---

## 🗂️ Repository Structure

```text
├── main.py                              # Experiment runner, console summary, and artifact exporter
├── problem.py                           # TreasureHuntProblem formulation, transition model, and map generator
├── uninformed.py                        # From-scratch BFS, DFS, UCS, and IDS implementations
├── visualizer.py                        # Plotting utilities for heatmaps, paths, and metric bar charts
├── treasure_hunt_search_report.html     # Comprehensive technical report (heuristics, local search & analysis)
├── results/
│   ├── phase1_metrics.csv               # Tabular performance metrics across all algorithms
│   ├── explored_paths.png               # 2x2 grid of solution trajectories and node expansion heatmaps
│   └── metrics_comparison.png           # 2x2 bar chart comparing cost, expansions, frontier size, and runtime
└── README.md                            # Project documentation
```

---

## 🗺️ Environment & State Space Formulation

* **Grid Dimensions**: $40 \times 40$ ($1,600$ total cells)
* **Walkable / Reachable States**: $1,101$ cells ($499$ impassable wall cells `#`)
* **State Encoding**: $s = (r, c, 0, 0)$ representing the agent's row and column coordinates
* **Action Space**: Deterministic cardinal ordering `UP`, `DOWN`, `LEFT`, `RIGHT`
* **Goal Test**: Terminates immediately upon entering `E = (39, 39)`

### Terrain & Step Costs

| Symbol | Terrain Type | Step Cost $c(s, a, s')$ | Deterministic Assignment Rule |
| :--- | :--- | :---: | :--- |
| `.`, `P`, `E`, `0–3` | Grass / Start / Exit / Markers | `1` | Default walkable floor cells |
| `S` | Sand | `3` | Assigned where $(7r + 13c) \bmod 17 = 0$ |
| `M` | Mud | `5` | Assigned where $(7r + 13c) \bmod 19 = 0$ |
| `#` | Impassable Wall | $\infty$ | $(c \bmod 4 = 3 \land r \bmod 4 \neq 2) \lor (r \bmod 4 = 3 \land c \bmod 4 \neq 2)$ |

---

## 🚀 Getting Started

### Prerequisites
* **Python 3.8+**
* **Matplotlib** (required for `visualizer.py` chart generation)

Install dependencies if needed:
```bash
pip install matplotlib
```

### Running the Experiments
Execute `main.py` from the root directory to run all search algorithms, print the state-space summary and metrics table to the console, and regenerate the output files in `./results/`:

```bash
python main.py
```

---

## 📊 Experimental Summary

| Algorithm | Found | Steps | Path Cost | Nodes Generated | Nodes Expanded | Max Frontier | Time (ms) | Optimality Property |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **BFS** | True | `78` | `102` | `2,374` | `1,101` | `38` | `7.510` | Step-optimal (unweighted) |
| **DFS** | True | `386` | `516` | `1,210` | `557` | `364` | `3.492` | Suboptimal (greedy depth-first) |
| **UCS** | True | `80` | **`88`** | `2,374` | `1,101` | `46` | `9.633` | **Cost-optimal** (weighted) |
| **IDS** | True | `78` | `102` | `709,221` | `332,916` | `72` | `2,306.062` | Step-optimal (high re-expansion) |

### Key Analytical Takeaways
1. **Step vs. Cost Trade-off**: **BFS** and **IDS** find the shortest-hop route (`78` steps) along the left perimeter, incurring a cost of `102` due to Sand and Mud tiles. **UCS** takes `2` additional steps (`80` steps) to weave through interior chambers and bypass high-penalty tiles, achieving the global minimum cost of **`88`**.
2. **Memory & Expansion Behavior**: **DFS** achieves the fastest runtime (`3.492 ms`) and fewest expansions (`557`) via deep vertical sweeps, at the expense of a heavily inflated path (`386` steps, cost `516`) and the largest peak frontier (`364` nodes).
3. **Cyclic Graph Overhead in IDS**: Iterative depth-bounding up to depth $d = 78$ causes repeated re-expansion of shallow states (`332,916` total expansions), making IDS roughly $239\times$ slower than UCS on this lattice.
4. **Heuristics & Local Search**: Equipping A* with the admissible Manhattan heuristic $h_1(r, c) = |r - 39| + |c - 39|$ preserves the optimal cost of `88` while pruning backward expansions. For trajectory-based local search initialized at the `78`-step BFS path, **Simulated Annealing** or multi-step subpath splicing is required to cross the $+2$-step barrier toward the `80`-step global optimum.
>>>>>>> 96fddd1f35f24a806c7df3f505cab8ffccb8780c
