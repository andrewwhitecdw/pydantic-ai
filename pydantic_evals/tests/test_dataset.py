from pydantic_evals.dataset import Case, Dataset


def test_add_case_allows_multiple_unnamed_cases():
    """Regression test: add_case should not treat None names as duplicates."""
    dataset = Dataset(name='test', cases=[Case(inputs=1)])
    dataset.add_case(inputs=2)
    assert len(dataset.cases) == 2
    assert dataset.cases[0].name is None
