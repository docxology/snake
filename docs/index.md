# Snake-in-the-Box Documentation

Welcome to the comprehensive documentation for the Snake-in-the-Box Python package. This package implements the heuristically-pruned breadth-first search algorithm from Ace (2025) for finding long induced paths in n-dimensional hypercube graphs.

## Documentation Structure

### Getting Started
- [Quick Start Guide](getting-started.md) - Get up and running quickly

### Algorithm Documentation
- [Algorithm Overview](algorithm/overview.md) - High-level algorithm description
- [Pruned BFS Algorithm](algorithm/pruned-bfs.md) - Detailed pruned BFS implementation
- [Canonical Form](algorithm/canonical-form.md) - Kochut's canonical form for symmetry reduction
- [Priming Strategy](algorithm/priming-strategy.md) - Extending snakes from lower dimensions
- [Fitness Evaluation](algorithm/fitness-evaluation.md) - Fitness functions for pruning

### Architecture
- [Package Structure](architecture/package-structure.md) - Package organization
- [Data Structures](architecture/data-structures.md) - Core data structures
- [Module Dependencies](architecture/module-dependencies.md) - Module relationships
- [Memory Management](architecture/memory-management.md) - Memory optimization strategies

### API Reference
- [Core Module API](api/core.md) - Core data structures and utilities
- [Search Module API](api/search.md) - Search algorithms
- [Utils Module API](api/utils.md) - Utility functions
- [Benchmarks API](api/benchmarks.md) - Known records and profiling
- [Analysis API](api/analysis.md) - Analysis and reporting functions

### Usage Guides
- [Basic Usage](guides/basic-usage.md) - Basic usage examples
- [Advanced Usage](guides/advanced-usage.md) - Advanced patterns and techniques
- [Visualization](guides/visualization.md) - Visualization guide
- [Performance Tuning](guides/performance-tuning.md) - Performance optimization

### Theory
- [Hypercube Graphs](theory/hypercube-graphs.md) - Hypercube graph theory
- [Snake Constraints](theory/snake-constraints.md) - Snake-in-the-box constraints
- [Hamming Distance](theory/hamming-distance.md) - Hamming distance properties
- [Complexity Analysis](theory/complexity-analysis.md) - Computational complexity

### Diagrams
- [Package Architecture](diagrams/package-architecture.md) - Package structure diagrams
- [Algorithm Flow](diagrams/algorithm-flow.md) - Algorithm flowcharts
- [Search Tree](diagrams/search-tree.md) - Search tree visualizations
- [Data Flow](diagrams/data-flow.md) - Data flow diagrams

## Manuscript and evidence

- [Canonical methods manuscript and render recipe](manuscript/README.md)
- [Reference guide](reference/README.md) for the [Ace publication](reference/ace-2025.pdf), its [transcription](reference/ace-2025-text.md), and record verification
- [Retained search artifacts](../output/)
- [Historical planning and verification records](archive/README.md)

## Quick Links

- [Installation](getting-started.md#installation)
- [Basic Example](getting-started.md#basic-example)
- [Algorithm Overview](algorithm/overview.md)
- [API Reference](api/core.md)
- [Package Architecture Diagram](diagrams/package-architecture.md)
- [Algorithm Flow Diagram](diagrams/algorithm-flow.md)

## Documentation by Topic

### For New Users
1. Start with [Getting Started](getting-started.md)
2. Read [Basic Usage](guides/basic-usage.md)
3. Explore [Examples](../snake_in_box/examples/)

### For Understanding the Algorithm
1. Read [Algorithm Overview](algorithm/overview.md)
2. Study [Pruned BFS Algorithm](algorithm/pruned-bfs.md)
3. Review [Algorithm Flow Diagram](diagrams/algorithm-flow.md)
4. Understand [Canonical Form](algorithm/canonical-form.md)

### For Advanced Usage
1. See [Advanced Usage Guide](guides/advanced-usage.md)
2. Learn [Priming Strategy](algorithm/priming-strategy.md)
3. Optimize with [Performance Tuning](guides/performance-tuning.md)

### For Mathematical Background
1. Study [Hypercube Graphs](theory/hypercube-graphs.md)
2. Understand [Snake Constraints](theory/snake-constraints.md)
3. Review [Complexity Analysis](theory/complexity-analysis.md)

### For Implementation Details
1. Check [Package Structure](architecture/package-structure.md)
2. Review [Data Structures](architecture/data-structures.md)
3. Understand [Memory Management](architecture/memory-management.md)
4. See [Module Dependencies](architecture/module-dependencies.md)

## Reference

- **Paper**: Ace, Thomas E. "New Lower Bounds for Snake-in-the-Box in 11-, 12-, and 13-dimensional Hypercubes." (2025) doi:10.5281/zenodo.17538015
- **Repository**: [GitHub](https://github.com/docxology/snake)
- **Package**: `snake_in_box`

