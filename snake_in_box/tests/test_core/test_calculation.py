"""Tests for timeout enforcement in calculation and search."""

import time
import unittest
from unittest import mock

from snake_in_box.analysis.analyze_dimensions import analyze_single_dimension
from snake_in_box.core.calculation import calculate_snake_for_dimension
from snake_in_box.search.bfs_pruned import pruned_bfs_search
from snake_in_box.search.priming import prime_search


class TestTimeout(unittest.TestCase):
    """Test cases for timeout_hours and search deadlines."""

    def test_zero_timeout_returns_promptly(self):
        start = time.time()
        result = calculate_snake_for_dimension(
            3,
            use_known=False,
            memory_limit_gb=0.1,
            timeout_hours=0.0,
            verbose=False,
        )
        elapsed = time.time() - start

        self.assertTrue(result["timed_out"])
        self.assertIsNone(result["snake_node"])
        self.assertEqual(result["method"], "failed")
        self.assertEqual(result["metadata"].get("error"), "timeout")
        self.assertLess(elapsed, 1.0)

    def test_direct_search_deadline_returns_promptly(self):
        start = time.time()
        result = pruned_bfs_search(
            8, memory_limit_gb=1.0, verbose=False, deadline=time.time()
        )
        elapsed = time.time() - start

        self.assertIsNone(result)
        self.assertLess(elapsed, 1.0)

    def test_direct_search_tiny_timeout_marks_timed_out(self):
        result = pruned_bfs_search(
            7, memory_limit_gb=0.5, verbose=False, deadline=time.time() + 0.01
        )
        if result is not None:
            self.assertTrue(
                result._search_metadata.get("timed_out"),
                "partial result should record timeout termination",
            )

    def test_prime_search_respects_deadline(self):
        seed = [0, 1, 2, 0]
        start = time.time()
        result = prime_search(
            seed,
            target_dimension=6,
            memory_limit_gb=0.1,
            verbose=False,
            deadline=time.time(),
        )
        elapsed = time.time() - start

        self.assertLess(elapsed, 1.0)
        self.assertEqual(result, seed)

    def test_calculation_propagates_partial_search_on_timeout(self):
        result = calculate_snake_for_dimension(
            7,
            use_known=False,
            memory_limit_gb=0.5,
            timeout_hours=0.01 / 3600.0,
            verbose=False,
        )
        self.assertIn("timed_out", result)
        if result["snake_node"] is not None:
            self.assertTrue(result["timed_out"])


class TestGeneratedReuse(unittest.TestCase):
    """Dimensions 1-8 must be served from verified generation, not search."""

    def test_small_dimensions_use_generated_snakes_without_search(self):
        def fail_search(*args, **kwargs):
            raise AssertionError("generated dimensions must not start a search")

        with mock.patch(
            "snake_in_box.core.calculation.pruned_bfs_search", fail_search
        ), mock.patch(
            "snake_in_box.core.calculation.prime_search", fail_search
        ):
            for dim in range(1, 9):
                start = time.time()
                result = calculate_snake_for_dimension(
                    dim, use_known=True, verbose=False
                )
                elapsed = time.time() - start

                self.assertLess(elapsed, 1.0, f"dim {dim} was slow")
                self.assertEqual(result["method"], "generated")
                self.assertTrue(result["is_valid"], f"dim {dim} invalid")
                self.assertGreater(result["length"], 0)
                self.assertEqual(
                    result["metadata"].get("source"), "verified_generation"
                )
                self.assertEqual(
                    result["metadata"].get("generated_length"),
                    result["length"],
                )

    def test_analyze_single_dimension_uses_generated_snake(self):
        def fail_search(*args, **kwargs):
            raise AssertionError("dimension 7 must not start a search")

        with mock.patch(
            "snake_in_box.core.calculation.pruned_bfs_search", fail_search
        ):
            start = time.time()
            result = analyze_single_dimension(7, use_known=True, verbose=False)
            elapsed = time.time() - start

        self.assertLess(elapsed, 1.0)
        self.assertTrue(result["is_valid"])
        self.assertEqual(result["method"], "generated")
        self.assertEqual(result["length"], 26)


if __name__ == "__main__":
    unittest.main()