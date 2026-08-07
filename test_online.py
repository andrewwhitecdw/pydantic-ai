import unittest

import pydantic_evals.online as online_module
from pydantic_evals.online import _open_call_span


class TestOpenCallSpanArgConflict(unittest.TestCase):
    def test_no_keyword_conflict_for_reserved_span_names(self):
        """Regression: recorded args named _span_name or msg_template must not
        collide with the explicit logfire_span keyword arguments.
        """
        calls = []

        class FakeSpan:
            def __enter__(self):
                return self

            def __exit__(self, *exc):
                return None

            def set_attribute(self, key, value):
                calls.append((key, value))

        def fake_logfire_span(msg_template, *, _span_name=None, **attrs):
            calls.append((msg_template, _span_name, attrs))
            return FakeSpan()

        original_installed = online_module._LOGFIRE_INSTALLED
        original_logfire_span = online_module.logfire_span
        try:
            online_module._LOGFIRE_INSTALLED = True
            online_module.logfire_span = fake_logfire_span

            recorded = {'_span_name': 'user_value', 'msg_template': 'user_value', 'other': 'ok'}
            with _open_call_span('the_template', 'the_span_name', recorded) as span:
                pass

            self.assertEqual(len(calls), 1)
            msg, span_name, attrs = calls[0]
            self.assertEqual(msg, 'the_template')
            self.assertEqual(span_name, 'the_span_name')
            self.assertNotIn('_span_name', attrs)
            self.assertNotIn('msg_template', attrs)
            self.assertEqual(attrs.get('other'), 'ok')
        finally:
            online_module._LOGFIRE_INSTALLED = original_installed
