# API index — Snake-in-the-Box

The package `snake_in_box/` implements the pruned breadth-first search solver
and related analysis/visualization utilities. Detailed per-module references
are in [`core.md`](core.md), [`search.md`](search.md), [`analysis.md`](analysis.md),
[`benchmarks.md`](benchmarks.md), and [`utils.md`](utils.md).

| Area | Modules |
| --- | --- |
| Core graph model and validation | `snake_in_box/core/{hypercube,snake_node,transitions,validation,calculation}.py` |
| Search algorithms | `snake_in_box/search/{bfs_pruned,fitness,priming,parallel,crack}.py` |
| Analysis and reporting | `snake_in_box/analysis/{workflows,analyze_dimensions,dimension_feasibility,exponential_analysis,reporting}.py` |
| Visualization and export | `snake_in_box/utils/{visualize,visualize_advanced,performance_plots,export,canonical,graphical_abstract,outputs}.py` |
| Examples | `snake_in_box/examples/{simple_search,parallel_search}.py` |

## Verification and reference

```bash
MPLBACKEND=Agg python -m pytest -q
MPLBACKEND=Agg python -m docs.reproduce
```

See [`../verification.md`](../verification.md) for the gate records and
[`../index.md`](../index.md) for algorithm/theory documentation.
