# SymptoLog

A learning prototype exploring how a local LLM can match a free-text symptom description (in French) against a small medical knowledge base.

> **Not a medical device.** SymptoLog does not diagnose, triage or reliably detect emergencies. Its output has not been clinically validated. In an emergency in France, call 15 or 112.

## What works today

- A Streamlit interface with a single text input.
- A local model (`llama3.2` through Ollama and LangChain) that can call a tool.
- `trouver_top_maladie`: embeds the message and each entry of `medic_base/repertoire.json` (name and keywords) with `embeddinggemma`, then returns the entries whose cosine similarity is above 0.4.

## Not implemented yet

- Conversation memory: each message is processed on its own.
- Saving notes or building a health journal.
- Using the question trees in `medic_base/*.json` (including red flags). The app does not load them.
- Letting the chatbot edit the knowledge base: `gerer_repertoire` exists but is not connected.
- Validated structured output, tests and evaluation.

## How it works

```
message -> llama3.2 -> (optional) trouver_top_maladie -> llama3.2 -> answer
```

## Run

Requires Python and [Ollama](https://ollama.com).

```bash
ollama pull llama3.2
ollama pull embeddinggemma

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt matplotlib
streamlit run app.py
```

Run from the repository root: the knowledge base path depends on the working directory.

## Project structure

```
app.py                  Streamlit app and tool-calling loop
chatbot/functions.py    Text input
chatbot/prompt.py       System prompt
chatbot/repertoire.py   Read and edit the knowledge base
chatbot/words.py        Embedding similarity search
medic_base/             Keyword directory and question trees
```

## Next steps

1. Keep the conversation history in `st.session_state`.
2. Load the relevant question tree and check red flags in Python, not through the LLM.
3. Build a set of example messages with expected matches to choose the threshold.
4. Cache the knowledge base embeddings.
