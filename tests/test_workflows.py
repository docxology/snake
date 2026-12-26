"""Tests for analysis workflow result assembly and snake reuse."""

import os
import tempfile
import unittest
from unittest import mock

from snake_in_box.analysis import workflows
from snake_in_box.benchmarks.generation import get_snake_for_dimension
from snake_in_box.core.snake_node import SnakeNode
from snake_in_box.core.validation import validate_transition_sequence


class TestWorkflowResultAssembly(unittest.TestCase):
    """Test cases for validated result assembly and cached snake reuse."""

    def test_result_validation_matches_its_own_sequence(self):
        """Validity metadata must describe the exact stored sequence."""
        for dim in (1, 2, 3, 4, 5, 6, 7, 8, 9, 13):
            node = get_snake_for_dimension(dim)
            result = workflows._build_result_from_node(dim, node, "generated")
            is_valid, message = validate_transition_sequence(
                result["transition_sequence"], dim
            )
            self.assertEqual(result["is_valid"], is_valid)
            self.assertEqual(result["validation_message"], message)
            self.assertTrue(is_valid, f"dim {dim}: {message}")

    def test_basic_workflow_reuses_generated_snakes_without_search(self):
        """run_basic_analysis must not trigger a fresh search."""
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.object(workflows, "pruned_bfs_search") as search, \
                    mock.patch.object(
                        workflows, "generate_16d_panel", lambda *a, **k: None
                    ), mock.patch.object(
                        workflows, "visualize_snake_auto", lambda *a, **k: None
                    ):
                workflows.run_basic_analysis(output_base=tmp)

            self.assertTrue(
                os.path.exists(os.path.join(tmp, "reports", "validation_report.md"))
            )
            search.assert_not_called()

    def test_organized_workflow_reuses_generated_snakes_without_search(self):
        """run_organized_analysis must not trigger a fresh search."""
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.object(workflows, "pruned_bfs_search") as search, \
                    mock.patch.object(
                        workflows, "generate_16d_panel", lambda *a, **k: None
                    ), mock.patch.object(
                        workflows, "visualize_snake_auto", lambda *a, **k: None
                    ), mock.patch.object(
                        workflows, "visualize_snake_heatmap", lambda *a, **k: None
                    ), mock.patch.object(
                        workflows, "visualize_snake_3d_projection", lambda *a, **k: None
                    ), mock.patch.object(
                        workflows, "visualize_snake_transition_matrix",
                        lambda *a, **k: None
                    ):
                workflows.run_organized_analysis(output_base=tmp)

            self.assertTrue(
                os.path.exists(
                    os.path.join(tmp, "data", "analysis_results_comprehensive.json")
                )
            )
            search.assert_not_called()

    def test_generation_fallback_uses_workflow_search_symbol(self):
        """A missing generated snake must reach the workflow's search symbol."""
        original_get = workflows.get_snake_for_dimension

        def generate_except_7(dim):
            if dim == 7:
                return None
            return original_get(dim)

        def search_dimension(*args, **kwargs):
            return SnakeNode([0, 1, 2, 0, 3, 1, 0], kwargs["dimension"])

        with mock.patch.object(
            workflows, "get_snake_for_dimension", generate_except_7
        ), mock.patch.object(
            workflows, "pruned_bfs_search", side_effect=search_dimension
        ) as search:
            nodes, _ = workflows.generate_snakes_all_dimensions()

        search.assert_called_once()
        self.assertEqual(search.call_args.kwargs["dimension"], 7)
        self.assertIn(7, nodes)

    def test_basic_workflow_propagates_visualization_failure(self):
        """A visualization defect must surface instead of being discarded."""
        def broken_visualization(*args, **kwargs):
            raise RuntimeError("review visualization probe")

        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.object(
                workflows, "generate_16d_panel", lambda *a, **k: None
            ), mock.patch.object(
                workflows, "visualize_snake_auto", broken_visualization
            ):
                with self.assertRaisesRegex(
                    RuntimeError, "review visualization probe"
                ):
                    workflows.run_basic_analysis(output_base=tmp)

    def test_organized_workflow_propagates_visualization_failure(self):
        """run_organized_analysis must not swallow visualization failures."""
        def broken_visualization(*args, **kwargs):
            raise RuntimeError("review visualization probe")

        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.object(
                workflows, "generate_16d_panel", lambda *a, **k: None
            ), mock.patch.object(
                workflows, "visualize_snake_auto", broken_visualization
            ):
                with self.assertRaisesRegex(
                    RuntimeError, "review visualization probe"
                ):
                    workflows.run_organized_analysis(output_base=tmp)


if __name__ == "__main__":
    unittest.main()