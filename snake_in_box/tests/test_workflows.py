"""Tests for analysis workflow result assembly and snake reuse."""

import os
import tempfile
import unittest
from unittest import mock

from snake_in_box.analysis import workflows
from snake_in_box.benchmarks.generation import get_snake_for_dimension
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
        def fail_search(*args, **kwargs):
            raise AssertionError("workflow must not call search")

        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch(
                "snake_in_box.core.calculation.pruned_bfs_search", fail_search
            ), mock.patch(
                "snake_in_box.core.calculation.prime_search", fail_search
            ), mock.patch.object(
                workflows, "generate_16d_panel", lambda *a, **k: None
            ), mock.patch.object(
                workflows, "visualize_snake_auto", lambda *a, **k: None
            ):
                workflows.run_basic_analysis(output_base=tmp)

            self.assertTrue(
                os.path.exists(os.path.join(tmp, "reports", "validation_report.md"))
            )

    def test_organized_workflow_reuses_generated_snakes_without_search(self):
        """run_organized_analysis must not trigger a fresh search."""
        def fail_search(*args, **kwargs):
            raise AssertionError("workflow must not call search")

        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch(
                "snake_in_box.core.calculation.pruned_bfs_search", fail_search
            ), mock.patch(
                "snake_in_box.core.calculation.prime_search", fail_search
            ), mock.patch.object(
                workflows, "generate_16d_panel", lambda *a, **k: None
            ), mock.patch.object(
                workflows, "visualize_snake_auto", lambda *a, **k: None
            ), mock.patch.object(
                workflows, "visualize_snake_heatmap", lambda *a, **k: None
            ), mock.patch.object(
                workflows, "visualize_snake_3d_projection", lambda *a, **k: None
            ), mock.patch.object(
                workflows, "visualize_snake_transition_matrix", lambda *a, **k: None
            ):
                workflows.run_organized_analysis(output_base=tmp)

            self.assertTrue(
                os.path.exists(
                    os.path.join(tmp, "data", "analysis_results_comprehensive.json")
                )
            )


if __name__ == "__main__":
    unittest.main()