# main.py
import time
import matplotlib.pyplot as plt
from csp_timetable import variables, domains, is_valid
from backtracking import backtracking
from forward_checking import forward_checking

def run_experiment():
    metrics = {}
    start = time.perf_counter()
    solution_bt, nodes_bt = backtracking({}, variables, domains, is_valid)
    end = time.perf_counter()
    metrics['Backtracking'] = {
        "time": end - start,
        "nodes": nodes_bt,
        "solution": solution_bt
    }

    start = time.perf_counter()
    solution_fc, nodes_fc = forward_checking({}, variables, domains, is_valid)
    end = time.perf_counter()
    metrics['Forward Checking'] = {
        "time": end - start,
        "nodes": nodes_fc,
        "solution": solution_fc
    }

    return metrics

def plot_results(metrics):
    names = list(metrics.keys())
    times = [metrics[n]['time'] for n in names]
    nodes = [metrics[n]['nodes'] for n in names]

    BAR_COLOR = 'steelblue'

    _, axes = plt.subplots(1,2, figsize=(12,5))
    axes[0].bar(names, times, color=BAR_COLOR)
    axes[0].set_title("Execution Time (s)")
    axes[0].set_ylabel("Seconds")
    axes[1].bar(names, nodes, color=BAR_COLOR)
    axes[1].set_title("Nodes Explored")
    axes[1].set_ylabel("Nodes")
    plt.show()

if __name__ == "__main__":
    metrics = run_experiment()
    for method, m in metrics.items():
        print(f"{method}: Time={m['time']:.8f}s, Nodes={m['nodes']}")
    plot_results(metrics)
