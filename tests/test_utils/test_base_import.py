"""Exercise the base package in a fresh interpreter without plotting extras."""

import subprocess
import sys
from pathlib import Path
from textwrap import dedent


def test_search_and_validation_without_matplotlib():
    # The dev extra can load Matplotlib before pytest collects this test.
    program = dedent(
        """
        import sys

        sys.modules["matplotlib"] = None
        sys.modules["matplotlib.pyplot"] = None

        import snake_in_box as snake
        from snake_in_box.utils.visualization_helpers import create_figure_layout

        node = snake.pruned_bfs_search(3, memory_limit_gb=0.1, verbose=False)
        vertices = snake.transition_to_vertex(node.transition_sequence, node.dimension)
        valid, reason = snake.validate_snake(vertices)
        assert valid and len(vertices) == 5, (reason, vertices)

        for plot, arg in (
            (create_figure_layout, 1),
            (snake.visualize_snake_auto, node),
            (snake.generate_16d_panel, {}),
        ):
            try:
                plot(arg)
            except ImportError as exc:
                assert "matplotlib" in str(exc).lower()
            else:
                raise AssertionError(f"{plot.__name__} accepted a missing dependency")
        """
    )
    subprocess.run(
        [sys.executable, "-c", program],
        cwd=Path(__file__).resolve().parents[2],
        check=True,
        timeout=30,
    )
