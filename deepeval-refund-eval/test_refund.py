from deepeval import assert_test
from deepeval.metrics import FaithfulnessMetric
from deepeval.test_case import LLMTestCase

from judge import build_judge

QUESTION = "Can I return a gift card?"
PAGES = [
    "Gift cards are non-refundable.",
    "Customers can get a refund within 14 days of purchase.",
]

def make_metric():
    return FaithfulnessMetric(threshold=0.5, model=build_judge(), include_reason=True)

def test_faithful_answer():
    test_case = LLMTestCase(
        input=QUESTION,
        actual_output="Gift cards are non-refundable, so we cannot return a gift card.",
        retrieval_context=PAGES,
    )
    assert_test(test_case, [make_metric()])


def test_invented_answer():
    test_case = LLMTestCase(
        input=QUESTION,
        actual_output="Yes, you can return gift cards within 30 days for a full refund.",
        retrieval_context=PAGES,
    )
    assert_test(test_case, [make_metric()])
