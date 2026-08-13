import pytest

from pydantic_evals import Case, Dataset


def test_add_case_allows_multiple_unnamed_cases():
    dataset = Dataset(name='test', cases=[Case(inputs=1)])
    dataset.add_case(inputs=2)
    dataset.add_case(inputs=3)

    assert len(dataset.cases) == 3
    assert all(case.name is None for case in dataset.cases)


def test_add_case_rejects_duplicate_named_cases():
    dataset = Dataset(name='test', cases=[Case(name='foo', inputs=1)])
    with pytest.raises(ValueError, match=r"Duplicate case name: 'foo'"):
        dataset.add_case(name='foo', inputs=2)


def test_add_case_named_case_does_not_conflict_with_unnamed_case():
    dataset = Dataset(name='test', cases=[Case(inputs=1)])
    dataset.add_case(name='foo', inputs=2)
    dataset.add_case(inputs=3)
