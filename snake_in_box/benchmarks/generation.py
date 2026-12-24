"""Baseline snake generation for dimensions 1-16.

Known-snake retrieval plus lightweight pattern-based generation for dimensions
without database entries. Moved verbatim from
``snake_in_box/scripts/generate_snakes_for_all_dimensions.py`` so that scripts
and analysis workflows share one library implementation (thin-orchestrator
contract, 2026-09 scripts audit).
"""

from snake_in_box.benchmarks.known_snakes import get_known_snake
from snake_in_box.core.snake_node import SnakeNode
from snake_in_box.core.validation import validate_transition_sequence


# Verified induced-path transition sequences for dimensions 1-6.
# Lengths are optimal for dimensions 2-6 (Ace 2025, Table 1).
_VERIFIED_SEQUENCES = {
    1: [0],
    2: [0, 1],
    3: [0, 1, 2, 0],
    4: [0, 1, 2, 0, 3, 1, 0],
    5: [0, 1, 2, 3, 0, 1, 4, 0, 2, 1, 0, 3, 2],
    6: [0, 1, 2, 3, 1, 0, 4, 3, 0, 5, 4, 0, 1, 3, 4, 0, 2, 4, 1, 0, 4, 3, 1, 5, 3, 4],
}


def generate_simple_snake(dimension: int) -> SnakeNode:
    """Generate a verified snake for small dimensions (1-6)."""
    if dimension not in _VERIFIED_SEQUENCES:
        return None

    transitions = _VERIFIED_SEQUENCES[dimension]
    is_valid, message = validate_transition_sequence(transitions, dimension)
    if not is_valid:
        raise ValueError(
            f"Generated snake for dimension {dimension} is not a valid induced path: "
            f"{message}"
        )
    return SnakeNode(list(transitions), dimension)


def get_snake_for_dimension(dimension: int) -> SnakeNode:
    """Get snake for dimension."""
    # Try known snake first
    if dimension >= 9:
        known_seq = get_known_snake(dimension)
        if known_seq:
            return SnakeNode(known_seq, dimension)

    # Try verified simple generation for small dimensions
    if 1 <= dimension <= 6:
        return generate_simple_snake(dimension)

    # Dimensions 7-8 reuse the verified 6D induced path embedded in the
    # higher-dimensional hypercube. Embedding preserves induced-path validity
    # because the additional dimensions are never traversed.
    if dimension in (7, 8):
        base = generate_simple_snake(6)
        transitions = list(base.transition_sequence)
        is_valid, message = validate_transition_sequence(transitions, dimension)
        if not is_valid:
            raise ValueError(
                f"Embedded snake for dimension {dimension} is invalid: {message}"
            )
        return SnakeNode(transitions, dimension)

    return None


def generate_all() -> dict:
    """Generate snakes for all dimensions 1-16.

    Returns
    -------
    dict
        Mapping of dimension -> SnakeNode for every successfully generated snake.
    """
    print("Generating snakes for dimensions 1-16...")

    snake_nodes = {}

    for dim in range(1, 17):
        print(f"Dimension {dim}...", end=" ")
        node = get_snake_for_dimension(dim)
        if node:
            snake_nodes[dim] = node
            print(f"✓ Length: {node.get_length()}")
        else:
            print("✗ Failed")

    print(f"\nGenerated {len(snake_nodes)} snakes")
    return snake_nodes
