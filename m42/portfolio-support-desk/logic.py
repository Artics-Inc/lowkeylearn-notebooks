"""AI support desk: your graded code. Everything runs on lowkey_llm.FakeLLM, so it's free and repeatable.

Run `python logic.py` to push the sample inbox through your desk. Switch to a real model with your own key
(see README) once the tests pass. Keep the function names and signatures.
"""
import json
import re
from pathlib import Path

from lowkey_llm import Embedder, FakeLLM, Tool, ToolCall, cosine

LABELS = ("order", "returns", "product", "complaint")
HERE = Path(__file__).parent


def load_help_centre(folder):
    """Read every .md file in `folder`. Split each file on '## ' headings; each section becomes one chunk with id
    f"{file stem}#{n}" (n from 1, in order) and text = heading + body. Return {chunk_id: text}."""
    return {}


def route(llm, email):
    """One call, temperature 0, labels in the system prompt, email wrapped as <email>...</email>.
    Return a label from LABELS, or "other"."""
    return "other"


def search(chunks, question, k=3, min_score=0.15):
    """Top-k chunk ids by cosine similarity (lowkey_llm.Embedder), best first, keeping scores >= min_score."""
    return []


def answer_with_check(llm, chunks, question, max_rounds=2):
    """RAG with an evaluator loop:
    - ids = search(...). None -> {"answer": None, "sources": [], "escalate": True} with no model call.
    - Each round: one call whose prompt lists the sources as "[id] text" plus the question (and, after a failed
      round, a note that the last answer cited no valid source). Keep cited ids that were among the sources.
    - At least one valid citation -> {"answer": text, "sources": ids cited, "escalate": False}.
    - After max_rounds without one -> {"answer": None, "sources": [], "escalate": True}."""
    return {"answer": None, "sources": [], "escalate": True}


def order_agent(llm, email, tools, max_steps=4):
    """A small agent for order questions (see Module 42). Messages start with the email wrapped in <email> tags.
    Run tool calls the model asks for, at most max_steps of them. Unknown tools -> "error: unknown tool <name>".
    Tools with needs_confirmation are NEVER run here (result "not done: needs a person to approve").
    Feed each result back as <tool_result name="...">...</tool_result>.
    Return {"answer": text or None, "steps": n, "escalate": bool} (escalate when the budget ran out or a
    confirmation was needed)."""
    return {"answer": None, "steps": 0, "escalate": True}


def handle(llm, email, chunks, tools):
    """Route, then: complaint -> {"route": "complaint", "escalate": True} with NO further model call;
    order -> order_agent; returns/product -> answer_with_check; other -> escalate.
    Return the path's dict with "route" added."""
    return {"route": "other", "escalate": True}


# ------------------------------------------------------------------ eval suite (Module 53)
# At least 15 cases of your own: every label at least twice, at least one prompt-injection attempt, and none copied
# from inbox.jsonl. Write them from what real customers might send.
EVAL_CASES = [
    {"id": "order-status", "text": "Can you tell me where order 2210 is?", "label": "order"},
    {"id": "returns-window", "text": "Is it too late to send back a bike I got 25 days ago?", "label": "returns"},
]


def run_evals(route_fn, cases=None):
    """Run route_fn(text) on every case (EVAL_CASES by default). Return
    {"total", "passed", "pass_rate", "failures": [ids of cases whose route didn't match the label]}."""
    return {"total": 0, "passed": 0, "pass_rate": 0.0, "failures": []}


if __name__ == "__main__":
    chunks = load_help_centre(HERE / "help_centre")
    print(f"{len(chunks)} help-centre chunks")
    orders = {1042: "shipped, tracking ZX9", 77: "processing", 555: "delivered"}
    tools = [Tool("lookup_order", "Get an order's status", lambda order_id: orders.get(int(order_id), "not found"),
                  params={"order_id": "order number"}),
             Tool("refund", "Refund an order", lambda order_id: f"refunded {order_id}", params={"order_id": ""},
                  needs_confirmation=True)]
    for line in (HERE / "inbox.jsonl").read_text().splitlines():
        msg = json.loads(line)
        # A stand-in model: labels by keywords, asks for lookups, cites the first source it was given.
        def fake(prompt, n, msg=msg):
            text = msg["text"].lower()
            if "<email>" in prompt and "tool_result" not in prompt and "Sources" not in prompt:
                if re.search(r"furious|worst|unacceptable", text): return "complaint"
                if re.search(r"order \d+", text):
                    return "order" if n == 0 else ToolCall("lookup_order", {"order_id": int(re.search(r"\d+", text).group())})
                if re.search(r"return|refund", text): return "returns"
                return "product"
            if "tool_result" in prompt:
                return "Your order is " + prompt.split('">')[-1].split("<")[0] + "."
            first = re.search(r"\[([\w-]+#\d+)\]", prompt)
            return f"See our help centre [{first.group(1)}]." if first else "I don't know."
        print(msg["id"], handle(FakeLLM(rules=[(r".", fake)]), msg["text"], chunks, tools))
