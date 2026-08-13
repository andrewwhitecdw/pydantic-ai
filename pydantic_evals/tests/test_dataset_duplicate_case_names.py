import pytest

from pydantic_evals import Case, Dataset


def test_dataset_duplicate_generated_case_name():
    with pytest.raises(ValueError, match="Duplicate case name: 'Case 1'"):
        Dataset(
            name='test',
            cases=[
                Case(inputs='foo'),
                Case(name='Case 1', inputs='bar'),
            ],
        )


def test_dataset_duplicate_explicit_case_name():
    with pytest.raises(ValueError, match="Duplicate case name: 'foo'"):
        Dataset(
            name='test',
            cases=[
                Case(name='foo', inputs='a'),
                Case(name='foo', inputs='b'),
            ],
        )


def test_dataset_unique_generated_case_names():
    dataset = Dataset(name='test', cases=[Case(inputs='a'), Case(inputs='b')])
    assert len(dataset.cases) == 2
