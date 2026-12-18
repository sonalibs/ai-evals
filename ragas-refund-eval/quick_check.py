import asyncio

from ragas.metrics.collections import Faithfulness

from judge import build_judge

judge_llm = build_judge()
faithfulness = Faithfulness(llm=judge_llm)

result = asyncio.run(
    faithfulness.ascore(
        user_input="Can I return a gift card?",
        response="Gift cards are non-refundable, and they expire after 12 months.",
        retrieved_contexts=[
            "Gift cards are non-refundable.",
            "Customers can get a refund within 14 days of purchase.",
        ],
    )
)
print(f"faithfulness = {result.value:.2f}")
