# Grievance Triage Agent

Classifies a complaint, sets its priority, drafts a reply and waits for a person to approve it. Built with LangGraph. All complaints are made up.

## Run
1. Install [Ollama](https://ollama.com), then `ollama pull qwen2.5:7b`.
2. `pip install -r requirements.txt`
3. `python main.py`

## Check
    python -m pytest -q     # workflow tests, no model needed
    python evaluate.py      # accuracy on 40 synthetic complaints

**My result:** _add model name and accuracy after running evaluate.py_

## How it works
`classify -> write_draft -> human review (pause) -> end`

LangGraph's `interrupt` pauses the run and resumes it with the reviewer's decision. Nothing is sent anywhere; this is a demo.

## Limits
- 40 short, clear, English examples. Real complaints are messier and often in Sindhi or Urdu.
- Priority is not evaluated.
- Pending reviews are held in memory and lost on exit.

## Questions to be able to answer
- Why keep a person in the loop? A wrong or over-promising reply affects a real person.
- What if the model returns nonsense? It is marked unclassified and high priority.
- What is prompt injection, and what limits its damage here? No tools to misuse, and human approval.
