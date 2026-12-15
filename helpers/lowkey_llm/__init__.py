"""lowkey_llm: a tiny, repeatable stand-in for a language model, plus tools and embeddings.

Everything in LowkeyLearn's AI engineering phase is graded against `FakeLLM`, so lessons work
offline, cost nothing, and give the same answer every time. The point is to learn the
*orchestration* (chains, routers, loops, agents). The model is the easy part to swap later.

    from lowkey_llm import FakeLLM
    llm = FakeLLM(rules=[(r"refund", "refunds"), (r"password|login", "tech")], default="general")
    llm.complete("I want a refund for order 12").text   # -> "refunds"
    llm.calls                                           # every call, in order

Real models are optional: `get_llm()` returns a real adapter only when you set
LOW_KEY_LEARNING_LLM=claude (or gemini) and the matching API key yourself.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import re
from dataclasses import dataclass, field
from typing import Any, Callable, Iterable

__all__ = [
    "FakeLLM", "Response", "ToolCall", "Tool", "Embedder", "cosine", "count_tokens", "estimate_cost",
    "BudgetExceeded", "get_llm", "image", "audio", "text_of",
]

_TOKEN = re.compile(r"\w+|[^\w\s]")


def count_tokens(text: str) -> int:
    """A rough token count: words and punctuation marks. Real tokenizers differ, but the shape is the same."""
    return len(_TOKEN.findall(text or ""))


def estimate_cost(input_tokens: int, output_tokens: int, usd_per_million_in: float = 3.0,
                  usd_per_million_out: float = 15.0) -> float:
    """Dollars for one call. Output tokens usually cost several times more than input tokens."""
    return input_tokens / 1e6 * usd_per_million_in + output_tokens / 1e6 * usd_per_million_out


@dataclass
class ToolCall:
    name: str
    args: dict = field(default_factory=dict)


@dataclass
class Response:
    text: str = ""
    tool_calls: list[ToolCall] = field(default_factory=list)
    input_tokens: int = 0
    output_tokens: int = 0

    @property
    def cost(self) -> float:
        return estimate_cost(self.input_tokens, self.output_tokens)

    def json(self) -> Any:
        """Parse the reply as JSON (models are often asked for structured output)."""
        return json.loads(self.text)


class BudgetExceeded(RuntimeError):
    """Raised when a FakeLLM is called more times than its `max_calls` allows."""


Reply = Any  # str | Response | ToolCall | callable(prompt, call) -> str | Response


def image(name: str, description: str) -> dict:
    """An image part for a message. The fake model "sees" the description; a real one sees the pixels.

        {"role": "user", "content": ["What is wrong here?", image("desk.png", "a cracked bike frame")]}
    """
    return {"type": "image", "name": name, "description": description}


def audio(name: str, transcript: str) -> dict:
    """An audio part. Real systems usually run speech-to-text first; here the transcript stands in for that."""
    return {"type": "audio", "name": name, "transcript": transcript}


def text_of(content: Any) -> str:
    """Flatten message content (a string, or a list of text, image and audio parts) into plain text."""
    if isinstance(content, str):
        return content
    if isinstance(content, dict):
        content = [content]
    out = []
    for part in content or []:
        if isinstance(part, str):
            out.append(part)
        elif part.get("type") == "image":
            out.append(f"[image {part.get('name', '')}: {part.get('description', '')}]")
        elif part.get("type") == "audio":
            out.append(f"[audio {part.get('name', '')}: {part.get('transcript', '')}]")
        else:
            out.append(str(part.get("text", "")))
    return " ".join(out)


def _as_text(prompt: str | list[dict]) -> str:
    if isinstance(prompt, str):
        return prompt
    return "\n".join(f"{m.get('role', 'user')}: {text_of(m.get('content', ''))}" for m in prompt)


def _last_user(prompt: str | list[dict]) -> str:
    if isinstance(prompt, str):
        return prompt
    users = [text_of(m.get("content", "")) for m in prompt if m.get("role") == "user"]
    return users[-1] if users else _as_text(prompt)


class FakeLLM:
    """A scripted or rule-based model that records every call.

    rules:    [(regex, reply), ...]; the first regex that matches the last user message wins.
    script:   [reply, reply, ...]; replies used in order, one per call (checked before rules).
    default:  the reply when nothing matches.
    max_calls: raise BudgetExceeded after this many calls (None = unlimited).

    A reply may be a string, a Response, a ToolCall (the model asks to use a tool), or a function
    `reply(prompt_text, call_number) -> str | Response`.
    """

    def __init__(self, rules: Iterable[tuple[str, Reply]] = (), script: Iterable[Reply] = (),
                 default: Reply = "OK", max_calls: int | None = None, name: str = "fake"):
        self.rules = [(re.compile(p, re.I), r) for p, r in rules]
        self.script = list(script)
        self.default = default
        self.max_calls = max_calls
        self.name = name
        self.calls: list[dict] = []

    def complete(self, prompt: str | list[dict], system: str = "", tools: list["Tool"] | None = None,
                 temperature: float = 0.0, **_: Any) -> Response:
        if self.max_calls is not None and len(self.calls) >= self.max_calls:
            raise BudgetExceeded(f"{self.name}: more than {self.max_calls} calls")
        text = _as_text(prompt)
        n = len(self.calls)
        self.calls.append({"prompt": text, "system": system, "tools": [t.name for t in tools or []],
                           "temperature": temperature})
        if self.script:
            reply = self.script.pop(0)
        else:
            user = _last_user(prompt)
            reply = next((r for pat, r in self.rules if pat.search(user)), self.default)
        if callable(reply) and not isinstance(reply, (Response, ToolCall)):
            reply = reply(text, n)
        if isinstance(reply, ToolCall):
            reply = Response(tool_calls=[reply])
        if isinstance(reply, str):
            reply = Response(text=reply)
        reply.input_tokens = count_tokens(system) + count_tokens(text)
        reply.output_tokens = count_tokens(reply.text) + sum(count_tokens(json.dumps(c.args)) for c in reply.tool_calls)
        return reply

    # handy summaries for tests and lessons
    @property
    def call_count(self) -> int:
        return len(self.calls)

    def prompts(self) -> list[str]:
        return [c["prompt"] for c in self.calls]

    def total_tokens(self) -> int:
        return sum(count_tokens(c["prompt"]) + count_tokens(c["system"]) for c in self.calls)


@dataclass
class Tool:
    """A function the model may ask to call. Keep tools small and give them the least power they need."""
    name: str
    description: str
    fn: Callable[..., Any]
    params: dict = field(default_factory=dict)  # {"arg": "what it means"}
    needs_confirmation: bool = False  # irreversible actions (refunds, deletes) should be confirmed

    def run(self, **args: Any) -> Any:
        unknown = set(args) - set(self.params)
        if self.params and unknown:
            raise ValueError(f"{self.name} got unexpected arguments: {sorted(unknown)}")
        return self.fn(**args)

    def spec(self) -> dict:
        return {"name": self.name, "description": self.description, "params": self.params}


class Embedder:
    """Turns text into a fixed-length vector by hashing words (no download, fully repeatable).

    Real embedding models capture meaning far better, but they are used in exactly the same way:
    embed every chunk once, embed the question, rank chunks by cosine similarity.
    """

    def __init__(self, dim: int = 256):
        self.dim = dim

    def embed(self, text: str) -> list[float]:
        vec = [0.0] * self.dim
        for word in re.findall(r"[a-z0-9]+", (text or "").lower()):
            if len(word) < 3 and not word.isdigit():
                continue  # skip tiny words like "a", "is", "to"
            h = int(hashlib.md5(word.encode()).hexdigest(), 16)
            vec[h % self.dim] += 1.0
        norm = math.sqrt(sum(v * v for v in vec)) or 1.0
        return [v / norm for v in vec]


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a)) or 1.0
    nb = math.sqrt(sum(y * y for y in b)) or 1.0
    return dot / (na * nb)


# ------------------------------------------------------------------ optional real models
class _HTTPModel:
    """Thin adapters with the same `complete()` shape as FakeLLM. Used only with your own key."""

    def __init__(self, model: str):
        self.model = model
        self.calls: list[dict] = []

    def complete(self, prompt, system: str = "", tools=None, temperature: float = 0.0, **_):  # pragma: no cover
        import httpx

        self.calls.append({"prompt": _as_text(prompt), "system": system})
        messages = prompt if isinstance(prompt, list) else [{"role": "user", "content": prompt}]
        return self._send(httpx, messages, system, temperature)


class ClaudeLLM(_HTTPModel):  # pragma: no cover - needs a real key
    def _send(self, httpx, messages, system, temperature):
        r = httpx.post("https://api.anthropic.com/v1/messages", timeout=60, headers={
            "x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01"},
            json={"model": self.model, "max_tokens": 1024, "system": system, "messages": messages,
                  "temperature": temperature})
        r.raise_for_status()
        data = r.json()
        text = "".join(b.get("text", "") for b in data.get("content", []))
        usage = data.get("usage", {})
        return Response(text=text, input_tokens=usage.get("input_tokens", 0), output_tokens=usage.get("output_tokens", 0))


class GeminiLLM(_HTTPModel):  # pragma: no cover - needs a real key
    def _send(self, httpx, messages, system, temperature):
        contents = [{"role": "user" if m["role"] == "user" else "model", "parts": [{"text": m["content"]}]}
                    for m in messages]
        r = httpx.post(f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent",
                       params={"key": os.environ["GEMINI_API_KEY"]}, timeout=60,
                       json={"contents": contents, "systemInstruction": {"parts": [{"text": system}]} if system else None,
                             "generationConfig": {"temperature": temperature}})
        r.raise_for_status()
        parts = r.json()["candidates"][0]["content"]["parts"]
        return Response(text="".join(p.get("text", "") for p in parts))


def get_llm(**fake_kwargs: Any):
    """FakeLLM by default. Set LOW_KEY_LEARNING_LLM=claude or gemini (plus that provider's key) to use a real model."""
    choice = os.environ.get("LOW_KEY_LEARNING_LLM", "").lower()
    if choice == "claude" and os.environ.get("ANTHROPIC_API_KEY"):  # pragma: no cover
        return ClaudeLLM(os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-5-5"))
    if choice == "gemini" and os.environ.get("GEMINI_API_KEY"):  # pragma: no cover
        return GeminiLLM(os.environ.get("GEMINI_MODEL", "gemini-2.5-flash"))
    return FakeLLM(**fake_kwargs)
