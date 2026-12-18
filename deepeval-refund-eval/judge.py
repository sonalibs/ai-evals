import os

from deepeval.models import GeminiModel

def build_judge():
    return GeminiModel(
        model="gemini-3.5-flash-lite",
        api_key=os.environ["GOOGLE_API_KEY"],
        temperature=0,
    )
