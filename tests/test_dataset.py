import unittest

from pydantic_evals import Case, Dataset


class TestDatasetAddCase(unittest.TestCase):
    def test_add_case_allows_multiple_unnamed_cases(self):
        # Dataset.__init__ allows multiple cases with name=None; add_case should too
        dataset = Dataset(name='test', cases=[Case(inputs=1)])
        dataset.add_case(inputs=2)
        self.assertEqual(len(dataset.cases), 2)
        self.assertIsNone(dataset.cases[0].name)
        self.assertIsNone(dataset.cases[1].name)

    def test_add_case_still_rejects_duplicate_named_cases(self):
        dataset = Dataset(name='test', cases=[Case(name='foo', inputs=1)])
        with self.assertRaisesRegex(ValueError, "Duplicate case name: 'foo'"):
            dataset.add_case(name='foo', inputs=2)


if __name__ == '__main__':
