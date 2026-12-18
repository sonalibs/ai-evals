from deepeval.metrics import FaithfulnessMetric
from deepeval.test_case import LLMTestCase

from judge import build_judge

metric = FaithfulnessMetric(threshold=0.5, model=build_judge(), include_reason=True)

test_case = LLMTestCase(
    input="Can I return a gift card?",
    actual_output="No, gift cards are non-refundable.",
    retrieval_context=[
        "Gift cards are non-refundable.",
        "Customers can get a refund within 14 days of purchase.",
    ],
)

metric.measure(test_case)
print(f"score = {metric.score}")
print(f"passed = {metric.is_successful()}")
print(f"reason = {metric.reason}")
