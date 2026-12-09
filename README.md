# SymptoLog

A learning prototype of a French-language pre-consultation chatbot. The user describes their symptoms in plain words; a local LLM looks up the closest conditions in a small medical knowledge base and asks follow-up questions, so that a structured summary can be handed to a doctor.

> ⚠️ **Not a medical device.** SymptoLog does not diagnose and does not reliably detect emergencies. Its output has not been clinically validated. In France, in an emergency, call **15** (SAMU) or **112**. If you are having suicidal thoughts, call **3114** (free, 24/7).

## Features

- **Streamlit chat interface** with conversation history kept for the whole session (`st.session_state`).
- **Local LLM** (`llama3.2` via [Ollama](https://ollama.com) and LangChain): no data leaves your machine.
- **Tool calling**: the model can call `trouver_top_maladie`, which ranks the conditions of the knowledge base by semantic similarity with the user's message.
- **Medical knowledge base** in JSON:
  - a keyword directory of 13 conditions;
  - 5 question trees (sore throat, headache, abdominal pain, urinary symptoms, low back pain), with red-flag symptoms marked.
- **Knowledge-base editing tool** (`gerer_repertoire`): adds a condition or keywords to the directory. It exists but is not yet connected to the chatbot.

## How it works

```mermaid
flowchart LR
    U["User message"] --> L1["llama3.2"]
    L1 -- "tool call" --> T["trouver_top_maladie"]
    T --> E["embeddinggemma embeddings<br/>cosine similarity > 0.4"]
    E --> R[("repertoire.json")]
    T -- "scores" --> L2["llama3.2"]
    L1 -- "no tool" --> A["Answer"]
    L2 --> A
```

1. The message is added to the conversation history and sent to the model with the system prompt (`chatbot/prompt.py`).
2. If the model decides to call `trouver_top_maladie`, the tool embeds the message and each directory entry (name and keywords) with `embeddinggemma`. It returns every condition whose cosine similarity is above 0.4, with its score.
3. The result goes back to the model, which writes its reply.

## Knowledge base

`medic_base/repertoire.json` maps each condition to the words a patient might use:

```json
"crise_migraine": {
    "nom": "Crise de migraine",
    "mots_cles": ["mal de tete", "unilaterale", "pulsatile", "photophobie", "..."]
}
```

Each question tree (`medic_base/*.json`) lists, for one reason for consultation, the symptoms to check:

| Field | Meaning |
|---|---|
| `drapeau_rouge` | Red flag: a symptom that calls for urgent care |
| `question_patient` | The question in everyday words, for the patient |
| `terme_medical` | The medical term, for the doctor's summary |
| `poids_hypotheses` | How much the symptom supports each hypothesis (0 to 1) |

Keywords are lowercase and without accents: normalise user text the same way before any keyword matching.

## Getting started

Requirements: Python 3.10+ and [Ollama](https://ollama.com) running locally.

```bash
ollama pull llama3.2
ollama pull embeddinggemma

git clone https://github.com/leolebon/SymptoLog.git
cd SymptoLog
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt matplotlib
streamlit run app.py
```

Run the app **from the repository root**: the knowledge base path is resolved from the current working directory.

## Project structure

```
app.py                   Streamlit app, conversation history and tool-calling loop
chatbot/
├── prompt.py            System prompt
├── words.py             Embedding similarity search (trouver_top_maladie)
├── repertoire.py        Read and edit the keyword directory
└── functions.py         Text input helper (not used by app.py)
medic_base/
├── repertoire.json      Keyword directory (13 conditions)
└── *.json               Question trees with red flags
```

## Current limitations

- **The question trees are not loaded yet.** The system prompt refers to their fields (`question_patient`, `drapeau_rouge`, `poids_hypotheses`), but the model never receives them.
- **Red flags are not checked in code.** Emergency detection currently depends entirely on the model.
- **One round of tool calls per message.** If the model asks for a second tool call after the first result, it is not executed.
- **Embeddings are recomputed for the whole directory on every search.**
- **No tests or evaluation set** to measure how well conditions are matched or how the 0.4 threshold performs.

## Roadmap

- [x] Chat interface with conversation history
- [x] Similarity search over the keyword directory
- [ ] Load the matching question tree and ask its questions one by one
- [ ] Check red flags in Python, independently of the model, and point to 15 / 112
- [ ] Connect `gerer_repertoire` to the chatbot
- [ ] Cache the directory embeddings
- [ ] Build a test set of example messages with expected matches, and tune the threshold
- [ ] Export the summary for the doctor
