import os

from openai import AsyncOpenAI
from ragas.llms import llm_factory
from ragas.embeddings import embedding_factory

GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
MODEL_NAME = "gemini-3.5-flash-lite"


def build_judge():
    client = AsyncOpenAI(
        api_key=os.environ["GEMINI_API_KEY"],
        base_url=GEMINI_BASE_URL,
        max_retries=5,
    )

    settings = {"max_tokens": 4096, "reasoning_effort": "low"}
    return llm_factory(MODEL_NAME, client=client, **settings)

def build_embeddings():
    client = AsyncOpenAI(
        api_key=os.environ["GEMINI_API_KEY"],
        base_url=GEMINI_BASE_URL,
        max_retries=5,
    )
    return embedding_factory("openai", model="gemini-embedding-001", client=client)

