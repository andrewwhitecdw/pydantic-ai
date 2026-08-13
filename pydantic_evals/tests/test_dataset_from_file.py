from pathlib import Path
from typing import Any

from pydantic_evals import Case, Dataset


def test_from_file_accepts_string_or_path(tmp_path: Path) -> None:
    dataset = Dataset[dict, Any, Any](
        name='test_dataset',
        cases=[Case(name='test_case', inputs={'x': 1}, expected_output=2)],
    )
    file_path = tmp_path / 'test_dataset.yaml'
    dataset.to_file(file_path)

    loaded_from_str = Dataset[dict, Any, Any].from_file(str(file_path))
    loaded_from_path = Dataset[dict, Any, Any].from_file(file_path)

    assert loaded_from_str.name == dataset.name
    assert loaded_from_path.name == dataset.name
    assert loaded_from_str.cases[0].name == dataset.cases[0].name
    assert loaded_from_path.cases[0].name == dataset.cases[0].name
    assert loaded_from_str.cases[0].inputs == dataset.cases[0].inputs
    assert loaded_from_path.cases[0].inputs == dataset.cases[0].inputs
