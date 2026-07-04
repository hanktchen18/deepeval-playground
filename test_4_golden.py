from deepeval import evaluate
from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from deepeval.metrics import GEval
from deepeval.dataset import EvaluationDataset, Golden

correctness_metric = GEval(
    name='Correctness',
    criteria="Check if the actual output is the same as the expected output. Don't focus too much on the formatting. If the meaning is the same that's fine. It just has to be a true answer.",
    evaluation_params=[LLMTestCaseParams.ACTUAL_OUTPUT, LLMTestCaseParams.EXPECTED_OUTPUT],
    threshold=0.5
)

goldens = [
    Golden(input='What is the capital of France?', expected_output='Paris'),
    Golden(input='What is 12 * 3?', expected_output='36')
]

dataset = EvaluationDataset(goldens=goldens)

def simulate_LLM_answer(prompt):
    return {
        'What is the capital of France?': 'The capital is Paris.',
        'What is 12 * 3?': 'thirty-six'
    }[prompt]

for golden in dataset.goldens:
    dataset.add_test_case(
        LLMTestCase(
            input=golden.input,
            expected_output=golden.expected_output,
            actual_output=simulate_LLM_answer(golden.input)
        )
    )

evaluate(test_cases=dataset.test_cases, metrics=[correctness_metric])