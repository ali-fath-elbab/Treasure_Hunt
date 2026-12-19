<<<<<<< HEAD
=======
"""
main.py

Entry point for the CSAI 301 Phase I experiments.

Runs the four uninformed search algorithms (BFS, DFS, UCS, IDS) on the
Treasure Hunt problem, prints a comparison table to the terminal, and writes
three deliverables to results/:

    phase1_metrics.csv     - measured performance of each algorithm
    explored_paths.png     - explored cells and solution path per algorithm
    metrics_comparison.png - bar charts comparing the four algorithms

Run with:  python main.py
"""
>>>>>>> 96fddd1f35f24a806c7df3f505cab8ffccb8780c

import csv
import os
from statistics import mean

from problem import TreasureHuntProblem
from uninformed import bfs, dfs, ucs, ids
from informed import greedy_best_first, astar, manhattan_distance, euclidean_distance
from local_search import hill_climbing, simulated_annealing, genetic_algorithm
from visualizer import plot_explored_and_paths, plot_metrics_comparison, plot_local_search_convergence


<<<<<<< HEAD
def export_csv(results, filepath="results/all_algorithms_metrics.csv"):
=======
def export_csv(results, filepath="results/phase1_metrics.csv"):
    """
    Write the measured metrics to a CSV file for the report tables.

    Args:
        results: list of result dictionaries returned by the search algorithms.
        filepath: destination path; parent directories are created if needed.
    """
>>>>>>> 96fddd1f35f24a806c7df3f505cab8ffccb8780c
    directory = os.path.dirname(filepath)
    if directory:
        os.makedirs(directory, exist_ok=True)

    fieldnames = [
        "Algorithm",
        "Category",
        "Found",
        "Steps",
        "Path_Cost",
        "Nodes_Generated",
        "Nodes_Expanded",
        "Max_Frontier_Size",
        "Execution_Time_ms",
        "Search_Effort_Unit",
    ]

    def categorize(name):
        n = name.lower()
        if any(k in n for k in ["bfs", "dfs", "ucs", "ids"]):
            return "Uninformed"
        elif any(k in n for k in ["greedy", "a*"]):
            return "Heuristic"
        return "Local Search"

    with open(filepath, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for result in results:
            writer.writerow({
                "Algorithm": result["algorithm"],
                "Category": categorize(result["algorithm"]),
                "Found": result["found"],
                "Steps": len(result["path_actions"]),
                "Path_Cost": result["path_cost"],
                "Nodes_Generated": result["nodes_generated"],
                "Nodes_Expanded": result["nodes_expanded"],
                "Max_Frontier_Size": result["max_frontier_size"],
                "Execution_Time_ms": round(result["execution_time_ms"], 4),
                "Search_Effort_Unit": "Candidate evaluations" if result["algorithm"] == "Genetic Algorithm" else "Nodes expanded",
            })


def run_local_search_experiments(problem, seeds=range(10)):
    """Run the stochastic methods separately from the representative comparison run."""
    algorithms = [
        ("Hill Climbing", hill_climbing),
        ("Simulated Annealing", simulated_annealing),
        ("Genetic Algorithm", genetic_algorithm),
    ]
    trials = []
    summaries = []

    for name, run_fn in algorithms:
        runs = [run_fn(problem, seed=seed) for seed in seeds]
        for seed, result in zip(seeds, runs):
            trials.append({"Algorithm": name, "Seed": seed, **result})

        successful_costs = [result["path_cost"] for result in runs if result["found"]]
        summaries.append({
            "Algorithm": name,
            "Runs": len(runs),
            "Success_Rate_Percent": 100.0 * len(successful_costs) / len(runs),
            "Best_Successful_Path_Cost": min(successful_costs) if successful_costs else "",
            "Average_Successful_Path_Cost": mean(successful_costs) if successful_costs else "",
            "Worst_Successful_Path_Cost": max(successful_costs) if successful_costs else "",
            "Average_Execution_Time_ms": mean(result["execution_time_ms"] for result in runs),
        })
    return trials, summaries


def export_local_search_experiments(trials, summaries):
    os.makedirs("results", exist_ok=True)
    with open("results/local_search_trials.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "Algorithm", "Seed", "Found", "Path_Cost", "Execution_Time_ms",
            "Nodes_Generated", "Nodes_Expanded", "Max_Frontier_Size",
        ])
        writer.writeheader()
        for trial in trials:
            writer.writerow({key: trial[key.lower()] if key.lower() in trial else trial[key]
                             for key in writer.fieldnames})

    with open("results/local_search_summary.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=summaries[0].keys())
        writer.writeheader()
        writer.writerows(summaries)


def export_nine_algorithm_comparison(results):
    """Phase II's one-row-per-algorithm comparison (Manhattan is the baseline heuristic)."""
    properties = {
        "BFS": ("Complete", "Step-optimal"),
        "DFS": ("Complete on this finite graph", "No"),
        "UCS": ("Complete", "Cost-optimal"),
        "IDS": ("Complete", "Step-optimal"),
        "Greedy Best-First (Manhattan)": ("Complete on this finite graph", "No"),
        "A* (Manhattan)": ("Complete", "Cost-optimal"),
        "Hill Climbing": ("No", "No"),
        "Simulated Annealing": ("No finite-run guarantee", "No finite-run guarantee"),
        "Genetic Algorithm": ("No", "No"),
    }
    with open("results/nine_algorithm_comparison.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "Algorithm", "Runtime_ms", "Peak_Memory_Proxy", "Memory_Proxy_Unit",
            "Solution_Cost", "Completeness", "Optimality", "Search_Effort", "Search_Effort_Unit",
        ])
        writer.writeheader()
        for result in results:
            completeness, optimality = properties[result["algorithm"]]
            is_ga = result["algorithm"] == "Genetic Algorithm"
            writer.writerow({
                "Algorithm": result["algorithm"],
                "Runtime_ms": round(result["execution_time_ms"], 4),
                "Peak_Memory_Proxy": result["max_frontier_size"],
                "Memory_Proxy_Unit": "Population" if is_ga else "Frontier size",
                "Solution_Cost": result["path_cost"] if result["found"] else "",
                "Completeness": completeness,
                "Optimality": optimality,
                "Search_Effort": result["nodes_expanded"],
                "Search_Effort_Unit": "Candidate evaluations" if is_ga else "Nodes expanded",
            })


def main():
    """Run the full Phase I experiment and produce all output files."""
    problem = TreasureHuntProblem()
    stats = problem.get_state_space_stats()

<<<<<<< HEAD
    print("=" * 78)
    print("CSAI 301 - TREASURE HUNT SEARCH ALGORITHMS COMPARISON")
    print("=" * 78)
=======
    # Describe the formal model before showing the search results.
    print("=" * 72)
    print("CSAI 301 - PHASE I: TREASURE HUNT PROBLEM & STATE SPACE")
    print("=" * 72)
>>>>>>> 96fddd1f35f24a806c7df3f505cab8ffccb8780c
    print(
        f"Grid Dimensions         : {stats['rows']} x {stats['cols']} "
        f"({stats['total_cells']} total cells)"
    )
    print(
        f"Walkable Cells          : {stats['walkable_cells']} "
        f"(Walls: {stats['wall_cells']})"
    )
    print(
        f"Theoretical State Bound : {stats['theoretical_states']} states "
        "(one position-based state per walkable cell)"
    )
<<<<<<< HEAD
    print(
        f"Exact Reachable States   : {stats['reachable_states']} states"
    )
    print(f"Initial State           : {problem.get_initial_state()}")
    print(f"Exit Position           : {problem.exit_pos}")
    print("=" * 78)

    manhattan = lambda s: manhattan_distance(s, problem.exit_pos)
    euclidean = lambda s: euclidean_distance(s, problem.exit_pos)
    algorithm_registry = [
        ("BFS", lambda p: bfs(p)),
        ("DFS", lambda p: dfs(p)),
        ("UCS", lambda p: ucs(p)),
        ("IDS", lambda p: ids(p)),
        ("Greedy Best-First (Manhattan)", lambda p: greedy_best_first(p, manhattan)),
        ("Greedy Best-First (Euclidean)", lambda p: greedy_best_first(p, euclidean)),
        ("A* (Manhattan)", lambda p: astar(p, manhattan)),
        ("A* (Euclidean)", lambda p: astar(p, euclidean)),
        ("Hill Climbing", lambda p: hill_climbing(p)),
        ("Simulated Annealing", lambda p: simulated_annealing(p)),
        ("Genetic Algorithm", lambda p: genetic_algorithm(p)),
    ]

    results = []
    for name, run_fn in algorithm_registry:
        print(f"Running {name}...", end="\r", flush=True)
        res = run_fn(problem)
        res["algorithm"] = name
        results.append(res)
    print(" " * 40, end="\r")
=======
    print(f"Exact Reachable States : {stats['reachable_states']} states")
    print(f"Initial State         : {problem.get_initial_state()}")
    print(f"Exit Position         : {problem.exit_pos}")
    print("=" * 72)

    # Every algorithm solves the same problem instance.
    algorithms = [bfs, dfs, ucs, ids]
    results = [algorithm(problem) for algorithm in algorithms]
>>>>>>> 96fddd1f35f24a806c7df3f505cab8ffccb8780c

    header = (
        f"{'Algorithm':<20} | {'Found':<5} | {'Steps':<5} | {'Cost':<5} | "
        f"{'Generated':<9} | {'Expanded':<8} | {'MaxFront':<8} | "
        f"{'Time (ms)':<9}"
    )
    print("\n" + header)
    print("-" * len(header))

    for result in results:
        print(
            f"{result['algorithm']:<20} | "
            f"{str(result['found']):<5} | "
            f"{len(result['path_actions']):<5} | "
            f"{result['path_cost']:<5} | "
            f"{result['nodes_generated']:<9} | "
            f"{result['nodes_expanded']:<8} | "
            f"{result['max_frontier_size']:<8} | "
            f"{result['execution_time_ms']:<9.3f}"
        )

<<<<<<< HEAD
    print("-" * len(header))

    successful = [r for r in results if r["found"]]
    if successful:
        min_cost = min(r["path_cost"] for r in successful)
        min_steps = min(len(r["path_actions"]) for r in successful)
        cost_optimal_algos = [r["algorithm"] for r in successful if r["path_cost"] == min_cost]
        step_optimal_algos = [r["algorithm"] for r in successful if len(r["path_actions"]) == min_steps]

        print("\n" + "=" * 78)
        print("KEY COMPARATIVE INSIGHTS & ANALYSIS:")
        print("=" * 78)
        print(f"* Optimal Path Cost : {min_cost} achieved by {', '.join(cost_optimal_algos)}")
        print(f"* Optimal Step Count: {min_steps} steps achieved by {', '.join(step_optimal_algos)}")
        print(
            "* Heuristic Impact  : the Manhattan and Euclidean configurations are recorded\n"
            "                      separately so their exploration and cost can be compared."
        )
        print(
            "* Local Search Trade-offs:\n"
            "  - Hill Climbing: Fast and greedy; escapes dead ends via random restarts.\n"
            "  - Simulated Annealing: Probabilistically accepts worse moves to climb out of local minima.\n"
            "  - Genetic Algorithm: Population-based global search combining crossover and mutation."
        )
        print("=" * 78)

    local_trials, local_summaries = run_local_search_experiments(problem)
    export_csv(results, "results/all_algorithms_metrics.csv")
    export_local_search_experiments(local_trials, local_summaries)
    nine_algorithm_results = [
        result for result in results
        if "Euclidean" not in result["algorithm"]
    ]
    export_nine_algorithm_comparison(nine_algorithm_results)
=======
    # The cheapest successful run is the cost-optimal reference (UCS).
    successful_results = [r for r in results if r["found"]]
    if successful_results:
        optimal_cost = min(r["path_cost"] for r in successful_results)
        print(
            "\nNote: The goal is reached immediately when the agent enters Exit E. "
            "BFS and IDS are optimal in number of steps; UCS is optimal in "
            "weighted path cost."
        )
        print(f"Lowest weighted path cost among successful results = {optimal_cost}.")
    else:
        print("\nNo algorithm found a path to the exit.")
>>>>>>> 96fddd1f35f24a806c7df3f505cab8ffccb8780c

    plot_explored_and_paths(problem, results, "results/explored_paths.png")
    plot_metrics_comparison(results, "results/metrics_comparison.png")
    plot_local_search_convergence(
        [result for result in results if result["algorithm"] in {
            "Hill Climbing", "Simulated Annealing", "Genetic Algorithm"
        }],
        "results/local_search_convergence.png",
    )

    print("\nSaved artifacts to ./results/:")
    print("  - results/all_algorithms_metrics.csv")
    print("  - results/nine_algorithm_comparison.csv")
    print("  - results/local_search_trials.csv")
    print("  - results/local_search_summary.csv")
    print("  - results/explored_paths.png")
    print("  - results/metrics_comparison.png")
    print("  - results/local_search_convergence.png")


if __name__ == "__main__":
    main()
