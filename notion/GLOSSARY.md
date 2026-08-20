# Notion Model Behavior Engineer — Glossary

## Core Concepts

**Context Engineering**:
The practice of designing system prompts, tool prompts, and context structures that shape how an LLM behaves in a product. Not just "writing prompts" — it's about understanding how models respond to different context structures and iterating based on production data.

**System Prompt**:
The initial instruction given to an LLM that defines its role, behavior constraints, and output format. Separates "the rules" from "the user's query."

**Tool Prompt**:
A prompt that defines a tool/function the model can call — what it does, what parameters it takes, and when to use it. Critical for structured output and multi-step tasks.

**Eval (Evaluation)**:
A systematic measurement of model output quality. Includes datasets, metrics, and scoring functions. The core of the "define what good looks like" responsibility.

**Golden Dataset**:
A curated set of input-output pairs that represent ideal behavior. Used as the ground truth for eval scoring.

**LLM-as-a-Judge**:
Using one LLM to evaluate another LLM's output. Common approach for subjective dimensions (helpfulness, tone, safety) where automated metrics fall short.

**Hallucination**:
When an LLM generates plausible-sounding but factually incorrect information. A key quality dimension to measure and mitigate.

**Production Data Loop**:
The cycle of: log production LLM interactions → analyze for quality issues → update prompts/context → deploy → log again. The heartbeat of the Model Behavior Engineer role.

**Model Strategy**:
The decision framework for which frontier model to use for which task — trading off quality, latency, cost, and edge-case behavior.

## Evaluation Dimensions

**Correctness**:
Whether the model's output is factually accurate based on the provided context. Measurable via exact match, F1, or LLM-as-Judge.

**Faithfulness**:
Whether the model's output is grounded in the provided context (vs. making things up). Related to hallucination but specifically about context adherence.

**Relevance**:
Whether the output addresses the user's actual need. A correct but irrelevant answer is still a quality failure.

**Consistency**:
Whether the model gives the same (or appropriately varied) response to semantically identical inputs. Key for brand trust.

**Safety**:
Whether the model refuses harmful requests and avoids generating toxic, biased, or dangerous content.

## Observability

**Trace**:
A record of a single LLM request-response cycle, including input, output, timestamps, latency, and metadata. The unit of production observability.

**Span**:
A timed operation within a trace (e.g., "prompt preparation", "LLM call", "response processing"). Spans form the trace's timeline.

**Feedback Signal**:
User actions that indicate quality — thumbs up/down, edits, retention, rephrased queries. The primary way to measure quality at scale.

**Regression**:
When a model change (prompt update, model swap) decreases quality on one or more eval dimensions. The primary thing evals are designed to catch.
