from deepeval import assert_test
from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCase, SingleTurnParams

from judge import build_judge

QUESTION = "Can I get a refund after 20 days?"

def make_politeness_metric():
    return GEval(
        name="Politeness",
        criteria="The reply is polite and friendly, with no rude, dismissive or blunt wording.",
        evaluation_params=[SingleTurnParams.ACTUAL_OUTPUT],
        threshold=0.5,
        model=build_judge(),
    )

def test_polite_reply():
    test_case = LLMTestCase(
        input=QUESTION,
        actual_output="Hello! I'm sorry, but refunds are only available within 14 days of purchase. Let me know if I can help with anything else!",
    )
    assert_test(test_case, [make_politeness_metric()])


def test_rude_reply():
    test_case = LLMTestCase(
        input=QUESTION,
        actual_output="No. That is not correct. Read the policy.",
    )
    assert_test(test_case, [make_politeness_metric()])
