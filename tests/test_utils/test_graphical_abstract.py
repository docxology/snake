"""Tests for graphical abstract generation."""

import os
import tempfile
import unittest
import warnings
from unittest import mock

from snake_in_box.core.snake_node import SnakeNode
from snake_in_box.utils import graphical_abstract
from snake_in_box.utils.graphical_abstract import (
    generate_16d_panel,
    generate_panel_from_sequences,
    generate_panel_from_analysis_results,
)


class TestGraphicalAbstract(unittest.TestCase):
    """Test cases for graphical abstract."""

    def setUp(self):
        """Set up test fixtures."""
        self.snake_nodes = {}
        for dim in range(1, 5):  # Test with first 4 dimensions
            try:
                if dim == 1:
                    self.snake_nodes[dim] = SnakeNode([0], dim)
                elif dim == 2:
                    self.snake_nodes[dim] = SnakeNode([0, 1], dim)
                elif dim == 3:
                    self.snake_nodes[dim] = SnakeNode([0, 1, 2, 0], dim)
                elif dim == 4:
                    self.snake_nodes[dim] = SnakeNode([0, 1, 2, 0, 1], dim)
            except Exception:
                pass

    def test_generate_16d_panel(self):
        """Test 16D panel generation."""
        try:
            with tempfile.TemporaryDirectory() as tmp:
                output_file = os.path.join(tmp, "test_panel.png")
                generate_16d_panel(
                    self.snake_nodes, output_file=output_file, figsize=(10, 10)
                )
                self.assertTrue(os.path.exists(output_file))
        except ImportError:
            self.skipTest("matplotlib not available")

    def test_generate_panel_from_sequences(self):
        """Test panel generation from sequences."""
        try:
            sequences = {1: [0], 2: [0, 1], 3: [0, 1, 2, 0]}
            with tempfile.TemporaryDirectory() as tmp:
                output_file = os.path.join(tmp, "test_panel_sequences.png")
                generate_panel_from_sequences(
                    sequences, output_file=output_file, figsize=(10, 10)
                )
                self.assertTrue(os.path.exists(output_file))
        except ImportError:
            self.skipTest("matplotlib not available")

    def test_generate_panel_from_analysis_results(self):
        """Test panel generation from analysis results."""
        try:
            results = {
                1: {'snake_node': self.snake_nodes.get(1)},
                2: {'snake_node': self.snake_nodes.get(2)},
            }
            with tempfile.TemporaryDirectory() as tmp:
                output_file = os.path.join(tmp, "test_panel_results.png")
                generate_panel_from_analysis_results(
                    results, output_file=output_file, figsize=(10, 10)
                )
                self.assertTrue(os.path.exists(output_file))
        except ImportError:
            self.skipTest("matplotlib not available")

    def test_pca_failure_is_reported_with_context(self):
        """A PCA failure must warn before the two-dimension fallback."""
        def broken_pca(*args, **kwargs):
            raise RuntimeError("forced PCA failure")

        try:
            with tempfile.TemporaryDirectory() as tmp:
                output_file = os.path.join(tmp, "pca_fallback.png")
                with mock.patch.object(
                    graphical_abstract, "pca_projection", broken_pca
                ), warnings.catch_warnings(record=True) as caught:
                    warnings.simplefilter("always")
                    generate_16d_panel(
                        self.snake_nodes,
                        output_file=output_file,
                        figsize=(10, 10),
                    )
                self.assertTrue(os.path.exists(output_file))
                messages = [str(w.message) for w in caught]
                self.assertTrue(
                    any("forced PCA failure" in message for message in messages),
                    messages,
                )
                self.assertTrue(
                    any("dimension 4" in message for message in messages),
                    messages,
                )
        except ImportError:
            self.skipTest("matplotlib not available")

    def test_panel_rendering_failure_propagates(self):
        """Rendering defects must fail the test instead of being ignored."""
        def broken_plot(*args, **kwargs):
            raise RuntimeError("forced rendering failure")

        try:
            with tempfile.TemporaryDirectory() as tmp:
                output_file = os.path.join(tmp, "panel_failure.png")
                with mock.patch.object(
                    graphical_abstract, "_plot_snake_in_panel", broken_plot
                ):
                    with self.assertRaisesRegex(
                        RuntimeError, "forced rendering failure"
                    ):
                        generate_16d_panel(
                            self.snake_nodes,
                            output_file=output_file,
                            figsize=(10, 10),
                        )
        except ImportError:
            self.skipTest("matplotlib not available")


if __name__ == '__main__':
    unittest.main()

