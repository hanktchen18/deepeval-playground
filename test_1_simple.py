from deepeval import assert_test
from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from deepeval.metrics import GEval

def test_correctness():
    correctness_metric = GEval(
        name='Correctness',
        # Text explaining what this metric is about
        criteria="Check if the actual output is the same as the expected output. Don't focus too much on the formatting. If the meaning is the same that's fine. It just has to be a true answer.",
        # What the params get fed to the LLM for scoring
        evaluation_params=[LLMTestCaseParams.ACTUAL_OUTPUT, LLMTestCaseParams.EXPECTED_OUTPUT],
        # The min threshold to pass (if score >= threshold, pass)
        threshold=0.5
    )

    # Test case contains input, expected output, and actual output
    test_case = LLMTestCase(
        input="What's 5 divided by 2?",
        expected_output='2.5',
        actual_output='The result is 50 / 20'
    )

    # Assert test function: test test_case using correctness metric
    assert_test(test_case, [correctness_metric])