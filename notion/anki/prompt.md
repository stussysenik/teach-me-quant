# Anki Zero-to-Hero — Notion Model Behavior Engineer

## Instructions for the LLM

Generate a complete, self-contained Python script that builds an Anki deck for the
**Notion Model Behavior Engineer** role. Output ONLY the Python script — no
explanations, no markdown fences.

The deck model must use this exact CSS for dark-theme cards:

```css
.card {
  font-family: 'Inter', -apple-system, 'Segoe UI', sans-serif;
  font-size: 16px;
  line-height: 1.6;
  color: #e4e4e7;
  background-color: #0f0f1a;
  padding: 20px;
}
.card.night_mode {
  color: #e4e4e7;
  background-color: #0f0f1a;
}
code {
  font-family: 'JetBrains Mono', 'Fira Code', monospace;
  font-size: 0.9em;
  background: #18181b;
  padding: 0.15em 0.35em;
  border-radius: 4px;
}
.tag {
  display: inline-block;
  font-size: 0.65rem;
  font-weight: 600;
  padding: 0.1rem 0.4rem;
  border-radius: 3px;
  text-transform: uppercase;
  margin-right: 0.3rem;
  letter-spacing: 0.04em;
}
.l0 { background: #e0e7ff; color: #3730a3; }
.l1 { background: #dbeafe; color: #1e40af; }
.l2 { background: #fef3c7; color: #92400e; }
.l3 { background: #ede9fe; color: #5b21b6; }
.l4 { background: #fce7f3; color: #9d174d; }
.l5 { background: #dcfce7; color: #166534; }
.l6 { background: #fecaca; color: #991b1b; }
.hint {
  color: #a1a1aa;
  font-size: 0.85rem;
  font-style: italic;
  margin-top: 8px;
}
hr {
  border: none;
  border-top: 1px solid #27272a;
  margin: 12px 0;
}
```

## Card format

Each card has:
- **Front:** Question (bold, clear)
- **Back:** Answer + optional hint + mastery tag
- **Tags:** `notion-ai`, `mb-engineering`, `L0`/`L1`/etc

## Subdeck structure

```
Notion Model Behavior Engineer
  :: Zero2Hero :: 01-LLM-Architecture
  :: Zero2Hero :: 02-Context-Engineering
  :: Zero2Hero :: 03-Evals
  :: Zero2Hero :: 04-Observability
  :: Zero2Hero :: 05-Model-Strategy
  :: Zero2Hero :: 06-Production-Quality
  :: Zero2Hero :: 07-Communication
```

## Mastery Levels (L0–L6)

| Level | Focus                                   |
|-------|------------------------------------------|
| L0    | Primitives — definitions, the "what"     |
| L1    | Mechanics — how to use, syntax           |
| L2    | Composition — workflows, patterns        |
| L3    | Design — tradeoffs, architecture         |
| L4    | Diagnosis — debugging, anti-patterns     |
| L5    | Opinion — when X over Y, best practices  |
| L6    | Innovation — extending, novel approaches |

## Topic breakdown (at least 200 cards)

### 01-LLM-Architecture (30+ cards)
- Tokens, vocabulary, tokenization (BPE, WordPiece)
- Autoregressive generation
- Attention mechanism (high-level, for context engineers)
- Context window & lost-in-the-middle
- Temperature, top-k, top-p, repetition penalty
- System vs user vs assistant vs tool roles
- Training: pretraining → SFT → RLHF
- Key differences: Claude vs GPT vs Gemini

### 02-Context-Engineering (35+ cards)
- System prompt design patterns
- Role/persona prompts
- Explicit constraints vs. implicit shaping
- Chain-of-thought prompting
- Few-shot vs. zero-shot
- Structuring multi-turn context
- Tool prompt design
- Context compression strategies
- Prefix engineering
- The "show, don't tell" principle
- Iteration workflow for prompts

### 03-Evals (40+ cards)
- Eval design principles
- Golden datasets
- Automated metrics (BLEU, ROUGE, BERTScore, F1, exact match)
- LLM-as-a-Judge (methodology, pitfalls)
- Human evaluation (inter-rater reliability, cost)
- Eval dimensions: correctness, faithfulness, relevance, consistency, safety
- Regression testing
- A/B testing for prompts
- Eval dataset maintenance
- Braintrust platform concepts

### 04-Observability (25+ cards)
- Traces, spans, logging
- Production monitoring for LLMs
- User feedback signals (thumbs, edits, retention)
- Latency, cost tracking
- Error analysis
- Data drift detection
- Alerting on quality regressions

### 05-Model-Strategy (25+ cards)
- Benchmark interpretation (MMLU, HumanEval, etc.)
- Quality-latency-cost tradeoff
- Model selection criteria
- Evaluating new model releases
- Edge case testing
- Model behavior comparisons

### 06-Production-Quality (25+ cards)
- Hallucination detection and mitigation
- Safety guardrails
- Handling ambiguous inputs
- Multi-language quality
- Quality incident response

### 07-Communication (20+ cards)
- Writing quality reports
- Prioritization frameworks (severity x frequency)
- Stakeholder communication
- Postmortem writing
- Cross-functional collaboration patterns

## Script requirements

- Use `genanki`
- Random model ID and deck ID per run
- Output file: `Notion_Model_Behavior_Engineer_Z2H.apkg`
- File saved to the current directory
