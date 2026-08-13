from __future__ import annotations

import pytest

from pydantic_evals._task_run import run_task


def test_run_task_context_kwargs_available_during_run():
    with run_task() as get_kwargs:
        kwargs = get_kwargs()
        assert 'duration' in kwargs
        assert kwargs['duration'] == 0.0
        assert '_span_tree' in kwargs

    kwargs = get_kwargs()
    assert kwargs['duration'] >= 0.0


def test_run_task_context_kwargs_safe_after_exception():
    with pytest.raises(RuntimeError, match='boom'):
        with run_task() as get_kwargs:
            raise RuntimeError('boom')

    kwargs = get_kwargs()
    assert 'duration' in kwargs
