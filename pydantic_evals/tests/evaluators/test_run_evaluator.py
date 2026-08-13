from pydantic_evals.evaluators._run_evaluator import _MAPPING_OUTPUT_ADAPTER


def test_mapping_output_adapter_preserves_value_reason_keys():
    """Regression test for mapping outputs containing `value`/`reason` keys.

    Previously, the full ``EvaluatorOutput`` union adapter would coerce a dict
    with exactly these keys into a single ``EvaluationReason``, losing the
    intended result names. The dedicated mapping adapter must keep them as
    result names.
    """
    raw_results = {'value': True, 'reason': False}

    validated = _MAPPING_OUTPUT_ADAPTER.validate_python(raw_results)

    assert isinstance(validated, dict)
    assert set(validated.keys()) == {'value', 'reason'}
    assert validated['value'] is True
    assert validated['reason'] is False

    # Values that are themselves EvaluationReason-shaped dicts are still
    # parsed as reasons, not flattened.
    validated_with_reason = _MAPPING_OUTPUT_ADAPTER.validate_python({'summary': {'value': 1, 'reason': 'ok'}})
    assert validated_with_reason['summary'].value == 1
