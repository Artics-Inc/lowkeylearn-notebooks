# Design note (fill this in for your write-up)

## Pattern
Which patterns does the desk combine, and what does each path do?

## Why not the others
Why isn't the whole desk one agent? Why isn't it one prompt?

## Quality and evals
Router accuracy on `inbox.jsonl` (and more examples you add), retrieval hit rate, answer checks. Targets?

## Cost per request
Token estimates per path and the average across the inbox mix.

## Safety
Prompt injection (see message 9), refunds, what is never automated.

## Failure plan
Model down, retrieval weak, tool error, budget hit.
