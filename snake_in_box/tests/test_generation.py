"""Tests for baseline snake generation (snake_in_box.benchmarks.generation)."""

import unittest

from snake_in_box.benchmarks.generation import (
    generate_all,
    generate_simple_snake,
    get_snake_for_dimension,
)
from snake_in_box.core.snake_node import SnakeNode
from snake_in_box.core.validation import validate_transition_sequence


class TestGeneration(unittest.TestCase):
    """Test cases for pattern-based snake generation."""

    def test_generate_simple_snake_small_dimensions(self):
        """Dims 1-6 produce valid SnakeNodes with one edge per transition."""
        expected_lengths = {1: 1, 2: 2, 3: 4, 4: 7, 5: 13, 6: 26}
        for dim, expected in expected_lengths.items():
            node = generate_simple_snake(dim)
            self.assertIsInstance(node, SnakeNode)
            self.assertEqual(node.dimension, dim)
            self.assertEqual(node.get_length(), expected)
            is_valid, message = validate_transition_sequence(
                node.transition_sequence, dim
            )
            self.assertTrue(is_valid, f"dim {dim}: {message}")

    def test_generate_simple_snake_rejects_unpatterned_dimension(self):
        """Dimensions beyond the pattern table return None."""
        self.assertIsNone(generate_simple_snake(7))
        self.assertIsNone(generate_simple_snake(16))

    def test_get_snake_for_dimension_known_dimensions(self):
        """Dims with database entries (9-13) resolve to known snakes."""
        known_lengths = {9: 190, 10: 373, 11: 732, 12: 1439, 13: 2854}
        for dim, expected in known_lengths.items():
            node = get_snake_for_dimension(dim)
            self.assertIsInstance(node, SnakeNode)
            self.assertEqual(node.dimension, dim)
            self.assertEqual(node.get_length(), expected)

    def test_get_snake_for_dimension_constructed_dimensions(self):
        """Every dimension 1-13 yields a valid snake (generated or known)."""
        for dim in range(1, 14):
            node = get_snake_for_dimension(dim)
            self.assertIsInstance(node, SnakeNode, f"dim {dim} returned None")
            self.assertGreater(node.get_length(), 0)
            is_valid, message = validate_transition_sequence(
                node.transition_sequence, dim
            )
            self.assertTrue(is_valid, f"dim {dim} is invalid: {message}")

    def test_generated_dimensions_2_and_4_through_8_are_valid(self):
        """Generated baselines for dims 2 and 4-8 are induced paths."""
        for dim in (2, 4, 5, 6, 7, 8):
            node = get_snake_for_dimension(dim)
            self.assertIsInstance(node, SnakeNode, f"dim {dim} returned None")
            is_valid, message = validate_transition_sequence(
                node.transition_sequence, dim
            )
            self.assertTrue(is_valid, f"dim {dim} is invalid: {message}")

    def test_get_snake_for_dimension_beyond_records(self):
        """Dims without records or patterns return None."""
        self.assertIsNone(get_snake_for_dimension(14))
        self.assertIsNone(get_snake_for_dimension(16))

    def test_generate_all_covers_all_producible_dimensions(self):
        """generate_all returns nodes for exactly dims 1-13."""
        nodes = generate_all()
        self.assertEqual(sorted(nodes.keys()), list(range(1, 14)))


if __name__ == "__main__":
    unittest.main()
