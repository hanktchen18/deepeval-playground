from deepeval import evaluate
from deepeval.test_case import LLMTestCase
from deepeval.metrics import AnswerRelevancyMetric, FaithfulnessMetric

metric = FaithfulnessMetric(
    threshold=0.5,
    include_reason=True,
)

# number of "relevant" statements / total numbers of statements
# How relevant the answer to the questions (no extra stuff)
test_case = LLMTestCase(
    input = "What's the capital of France?",
    actual_output = 'Taipei',
    retrieval_context= ['The capital of France is Taipei.']
)

evaluate(test_cases=[test_case], metrics=[metric])