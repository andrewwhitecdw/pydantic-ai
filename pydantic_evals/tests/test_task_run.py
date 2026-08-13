from typing import Any

import pytest

from pydantic_evals._task_run import run_task
from pydantic_evals.otel.span_tree import SpanTree


def test_run_task_context_kwargs_inside_context():
    with run_task() as get_eval_context_kwargs:
        kwargs = get_eval_context_kwargs()

    assert set(kwargs.keys()) == {'attributes', 'metrics', 'duration', '_span_tree'}
    assert kwargs['duration'] == 0.0
    assert isinstance(kwargs['_span_tree'], SpanTree)


def test_run_task_context_kwargs_after_exception():
    get_eval_context_kwargs = None

    with pytest.raises(RuntimeError):
        with run_task() as get_eval_context_kwargs:
            raise RuntimeError('boom')

    assert get_eval_context_kwargs is not None
    kwargs = get_eval_context_kwargs()
    assert set(kwargs.keys()) == {'attributes', 'metrics', 'duration', '_span_tree'}
    assert kwargs['duration'] == 0.0
