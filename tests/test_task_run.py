import unittest

from pydantic_evals._task_run import run_task


class TestRunTask(unittest.TestCase):
    def test_get_eval_context_kwargs_inside_context(self):
        """Calling the returned callable inside the context should not raise."""
        with run_task() as get_eval_context_kwargs:
            ctx = get_eval_context_kwargs()

        self.assertIn('duration', ctx)
        self.assertIsInstance(ctx['duration'], float)
        self.assertGreaterEqual(ctx['duration'], 0.0)
        self.assertIn('_span_tree', ctx)
        self.assertIn('attributes', ctx)
        self.assertIn('metrics', ctx)

    def test_get_eval_context_kwargs_after_context(self):
        """Calling the returned callable after the context exits also works."""
        with run_task() as get_eval_context_kwargs:
            pass

        ctx = get_eval_context_kwargs()
        self.assertIn('duration', ctx)
        self.assertIsInstance(ctx['duration'], float)
