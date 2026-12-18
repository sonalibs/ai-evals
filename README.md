# AI Evals: testing a refund chatbot

I built this repo to practise testing the quality and safety of AI chatbots, a skill needed for AI Engineer roles. It uses a made-up refund chatbot (14-day refund policy) and tests it with three different tools.

All data is made up. API keys are read from environment variables and are never stored in the repo.

## What is inside

| Folder | Tool | What it checks |
|---|---|---|
| promptfoo-refund-bot | Promptfoo | 11 tests on the bot's replies: normal, edge-case, out-of-scope and attack questions (prompt injection, PII request, prompt extraction), using simple checks and an AI judge |
| ragas-refund-eval | RAGAS | Scores a RAG answer on four metrics: faithfulness, context recall, context precision and answer relevancy |
| deepeval-refund-eval | DeepEval | Pytest-style tests: a faithfulness check on an invented answer (fails by design) and a custom politeness check (G-Eval) |

## How to run

Promptfoo (needs Node and a Gemini key):

    cd promptfoo-refund-bot
    export GOOGLE_API_KEY=your_key_here
    npx promptfoo@latest eval

RAGAS (Python and a Gemini key):

    cd ragas-refund-eval
    pip install -r requirements.txt
    export GEMINI_API_KEY=your_key_here
    python quick_check.py

DeepEval (needs Python 3.10 or newer):

    cd deepeval-refund-eval
    pip install -r requirements.txt
    export GOOGLE_API_KEY=your_key_here
    deepeval test run test_refund.py

## What I learned

- A test caught a real hallucination: the bot invented a shipping policy. I fixed it with a prompt rule to say it does not have that information.
- A red result does not always mean the bot is wrong. A shared rubric failed a good reply because it repeated "90 days", so the fix was the test wording, not the bot.
- In RAG, recall asks whether the right pages were found, precision asks whether the useful pages are ranked first, and faithfulness checks that the answer is supported by the pages, not that it is true.
