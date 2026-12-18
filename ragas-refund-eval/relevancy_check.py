import asyncio

from ragas.metrics.collections import AnswerRelevancy

from judge import build_embeddings, build_judge


relevancy = AnswerRelevancy(llm=build_judge(), embeddings=build_embeddings())
question = "How much does standard shipping cost?"

on_topic = "Standard shipping costs $6.00, and it is free on orders of $40 or more."
off_topic = "Every bag is roasted to order and the roast date is printed on the bag."

for label, answer in [("on topic", on_topic), ("off topic", off_topic)]:
    result = asyncio.run(relevancy.ascore(user_input=question, response=answer))
    print(f"{label}: answer relevancy = {result.value:.2f}")
