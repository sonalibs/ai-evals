import asyncio

from ragas.metrics.collections import ContextPrecisionWithReference, ContextRecall

from judge import build_judge

judge_llm = build_judge()
precision = ContextPrecisionWithReference(llm=judge_llm)
recall = ContextRecall(llm=judge_llm)

question = "Can I return a used item?"
reference = "Used items cannot be returned."
pages = [
     "Used items cannot be returned.",
    "Standard shipping takes 3 to 5 business days.",
    "Our store is open from 9 AM to 6 PM.",
]

precision_score = asyncio.run(
    precision.ascore(user_input=question, reference=reference, retrieved_contexts=pages)
)
recall_score = asyncio.run(
    recall.ascore(user_input=question, reference=reference, retrieved_contexts=pages)
)
print(f"context precision = {precision_score.value:.2f}")
print(f"context recall = {recall_score.value:.2f}")
