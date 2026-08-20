#!/usr/bin/env python3
"""Generate Anki deck: Notion Model Behavior Engineer Zero-to-Hero."""

import genanki
import random

MODEL_ID = random.randint(10**10, 10**11 - 1)
DECK_ID = random.randint(10**10, 10**11 - 1)

CSS = """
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
"""

model = genanki.Model(
    MODEL_ID,
    'Notion Model Behavior Engineer',
    fields=[
        {'name': 'Question'},
        {'name': 'Answer'},
        {'name': 'Hint'},
        {'name': 'LevelTag'},
    ],
    templates=[{
        'name': 'Card 1',
        'qfmt': '<div>{{Question}}</div>',
        'afmt': '{{FrontSide}}<hr id="answer"><div>{{Answer}}</div><div class="hint">{{Hint}}</div><br><span class="tag {{LevelTag}}">{{LevelTag}}</span>',
    }],
    css=CSS,
)

decks_list = []

def c(subdeck, q, a, hint, level):
    """Add a card to the given subdeck."""
    full_name = f'Notion Model Behavior Engineer::Zero2Hero::{subdeck}'
    note = genanki.Note(
        model=model,
        fields=[q, a, hint, level],
        tags=[f'notion-ai', f'mb-engineering', level],
    )
    sd = genanki.Deck(random.randint(10**9, 10**10 - 1), full_name)
    sd.add_note(note)
    decks_list.append(sd)
    return note

decks_list = []

# ── 01-LLM-Architecture (30 cards) ──
c('01-LLM-Architecture',
  'What is a token in an LLM?',
  'The atomic unit an LLM processes — approximately 0.75 English words. The model\'s fixed vocabulary maps text to token IDs. BPE and WordPiece are common tokenization algorithms. Most models use 32K-200K token vocabularies.',
  'BPE and WordPiece are common. Most models use 32K-200K vocabularies.', 'L0')
c('01-LLM-Architecture',
  'How does autoregressive generation work?',
  'The model generates one token at a time, consuming its own output as input for the next prediction. Each step selects from a probability distribution over the full vocabulary. Errors early in a response cascade through later tokens.',
  'This is why early tokens constrain the entire response quality.', 'L0')
c('01-LLM-Architecture',
  'What does the attention mechanism do at a high level?',
  'For each token being generated, attention computes a weighted sum of all other tokens in the context. Tokens that are "relevant" get higher weights. This is how the model "looks back" at the prompt when deciding what to generate.',
  'Attention is the core innovation enabling long-range dependencies.', 'L0')
c('01-LLM-Architecture',
  'What is the difference between pre-training and SFT?',
  'Pre-training: next-token prediction on massive text corpora. SFT (Supervised Fine-Tuning): training on instruction-response pairs to follow directions. RLHF adds a third stage based on human preference rankings.',
  'Three stages: pre-training → SFT → RLHF.', 'L1')
c('01-LLM-Architecture',
  'What is the "lost in the middle" phenomenon?',
  'Tokens in the middle of a long context receive disproportionately less attention weight than tokens at the start or end. Information placed in the middle is more likely to be forgotten by the model. Discovered by Liu et al. 2023.',
  'Directly impacts context engineering — critical info goes at start or end.', 'L2')
c('01-LLM-Architecture',
  'How does temperature affect LLM output?',
  'Temperature flattens or sharpens the probability distribution. Low temp (0) = deterministic, always picks highest-probability token. High temp = more random/diverse outputs. Most production apps use 0.1-0.7.',
  'Creative tasks use higher temp; factual tasks use lower temp.', 'L1')
c('01-LLM-Architecture',
  'What is top-K sampling?',
  'Only sample from the K most likely next tokens. K=1 is greedy decoding. Higher K values allow more diversity. Often used in combination with temperature and top-P.',
  'Top-K is less adaptive than top-P but simpler to reason about.', 'L1')
c('01-LLM-Architecture',
  'What is top-P (nucleus) sampling?',
  'Sample from the smallest set of tokens whose cumulative probability exceeds P. P=0.9 means you sample from the top tokens that together have 90% probability. More adaptive than top-K.',
  'Dynamic candidate set size makes it preferred for many production systems.', 'L1')
c('01-LLM-Architecture',
  'What is a repetition penalty?',
  'A parameter that reduces the probability of tokens that have already appeared in the generated text. Higher penalty = less repetition but potentially less coherent. Typical values: 1.0 (none) to 1.2 (moderate).',
  'Useful for summarization and creative writing.', 'L1')
c('01-LLM-Architecture',
  'What are the four message roles in frontier LLM APIs?',
  'System, User, Assistant, and Tool. Each gets different attention treatment. System has highest persistence. User has recency bias. Tool enables function calling.',
  'Each role should be used differently in context engineering.', 'L2')
c('01-LLM-Architecture',
  'How does the system role differ from the user role in attention?',
  'System tokens are attended to throughout generation. User tokens at the start of the conversation may get less attention than those just before the model response. Critical instructions go in system; specific request in user message.',
  'System instructions persist; user instructions benefit from recency bias.', 'L3')
c('01-LLM-Architecture',
  'What is the context window?',
  'The maximum number of tokens the model can process in a single request. Current models range from 8K to 200K tokens. Longer context does not mean better — long contexts dilute attention.',
  'Longer context ≠ better understanding. Quality degrades with length.', 'L0')
c('01-LLM-Architecture',
  'What is the difference between sparse and dense attention?',
  'Dense attention: every token attends to every other (quadratic cost). Sparse: tokens only attend to a subset (linear cost). Most frontier models use optimized dense attention like FlashAttention.',
  'FlashAttention makes dense attention practical at long contexts.', 'L1')
c('01-LLM-Architecture',
  'What is a feed-forward network (FFN) in a transformer?',
  'After attention, each token goes through an FFN — typically a two-layer MLP with ReLU/GELU activation. This is where the model "thinks" about attended information. FFN layers account for ~2/3 of parameters.',
  'FFN layers dominate model parameter count.', 'L0')
c('01-LLM-Architecture',
  'How does RLHF change model behavior vs. SFT?',
  'RLHF optimizes for human preference rather than just next-token accuracy. Makes models more helpful, honest, and harmless. Can reduce diversity of responses. Different preference data produces different model personalities.',
  'RLHF is why Claude sounds different from GPT.', 'L2')
c('01-LLM-Architecture',
  'What is a logit?',
  'The raw, unnormalized output score for each token before softmax. Higher logits = higher probability after softmax. Temperature is applied BEFORE softmax by dividing logits by T.',
  'Logits → softmax → probability distribution.', 'L0')
c('01-LLM-Architecture',
  'What is softmax?',
  'The function that converts logits into a probability distribution summing to 1.0. softmax(x_i)=exp(x_i)/sum_j exp(x_j). Temperature is applied before softmax by scaling logits.',
  'Temperature is applied as logit / T before softmax.', 'L0')
c('01-LLM-Architecture',
  'What is the key practical difference between Claude and GPT for context engineers?',
  'Claude handles longer system prompts better; GPT excels at structured output (JSON, tool calls). Both are decoder-only transformers. Claude emphasizes helpfulness/honesty/harmlessness.',
  'Choose based on your specific context structure needs.', 'L3')
c('01-LLM-Architecture',
  'What is a KV cache?',
  'During autoregressive generation, the model caches Key and Value matrices from previously generated tokens to avoid recomputing attention. KV cache size is the main memory bottleneck during long generations.',
  'KV cache is why generation slows as response gets longer.', 'L1')
c('01-LLM-Architecture',
  'How does batch inference work?',
  'Multiple inputs processed simultaneously in parallel. Padding is added to shorter inputs to match the longest in the batch. Batch size is a key lever for throughput vs. latency tradeoff.',
  'Important for production serving efficiency.', 'L1')
c('01-LLM-Architecture',
  'What is a mixture-of-experts (MoE) architecture?',
  'Instead of one large FFN, MoE uses multiple "expert" sub-networks with a router selecting which experts to use per token. Only a subset activates per token, enabling larger total capacity with similar per-token compute.',
  'GPT-4 and Mixtral use MoE. More parameter-efficient, harder to serve.', 'L1')
c('01-LLM-Architecture',
  'What is the embedding layer?',
  'The first layer that maps each token ID to a high-dimensional vector. These embeddings capture semantic relationships between tokens. Embeddings can be extracted for search/similarity tasks independently of generation.',
  'Embeddings are useful for semantic search and clustering.', 'L0')
c('01-LLM-Architecture',
  'What is output token probability and why does it matter for evals?',
  'The model assigns a probability to each generated token. Low probability on the first token can indicate uncertainty. Token probabilities are an underutilized signal for quality monitoring.',
  'First-token probability is a leading indicator of response quality.', 'L2')
c('01-LLM-Architecture',
  'What is the difference between greedy decoding and sampling?',
  'Greedy: always pick the highest probability token (deterministic). Sampling: pick randomly from the probability distribution (controlled by temp/top-k/top-p). Greedy is safer; sampling is more varied.',
  'Greedy for factual precision; sampling for creative variety.', 'L1')
c('01-LLM-Architecture',
  'What is beam search?',
  'Keeps multiple candidate sequences ("beams") at each step, expanding all, then selects the best overall sequence. Rarely used in chat due to cost. More common in translation and summarization.',
  'Higher quality but significantly more expensive than greedy decoding.', 'L1')
c('01-LLM-Architecture',
  'How do LLMs handle out-of-vocabulary words?',
  'They don\'t — everything is tokenized. Unknown words split into subword tokens via BPE. E.g., "Unsupervised" → ["Un", "super", "vised"]. BPE handles any input by decomposition.',
  'BPE ensures no truly "unknown" words — just unusual token splits.', 'L1')
c('01-LLM-Architecture',
  'What is the role of layer normalization in transformers?',
  'Stabilizes training and inference by normalizing activations across features. Applied before or after attention and FFN sublayers. Placement (pre-norm vs. post-norm) affects training stability.',
  'Pre-norm is standard in modern architectures.', 'L0')
c('01-LLM-Architecture',
  'What is embedding dimensionality?',
  'The vector size representing each token. Larger = more capacity but more parameters. GPT-3: 12288. Determines the model\'s "resolution" for representing meaning.',
  'Set during training; cannot be changed. Determines representational capacity.', 'L0')
c('01-LLM-Architecture',
  'What is the "bitter lesson" in context of LLMs?',
  'Sutton\'s bitter lesson: general methods scaling with compute (next-token prediction + large models + lots of data) consistently beat human-engineered solutions. Scaling laws dominate architectural innovations.',
  'Model selection should prioritize capability per FLOP, not clever features.', 'L5')
c('01-LLM-Architecture',
  'What is an encoder-decoder vs decoder-only architecture?',
  'Encoder-decoder (T5, BART): reads full input first, then generates. Decoder-only (GPT, Claude): generates immediately. Decoder-only is now standard for chat. Encoder-decoder persists for translation.',
  'Decoder-only is simpler and scales better for conversational AI.', 'L1')

# ── 02-Context-Engineering (35 cards) ──
c('02-Context-Engineering',
  'What is a system prompt?',
  'The initial instruction defining the model\'s role, behavior constraints, and output format. Separate from the user\'s request. Attended to throughout generation. Most important instructions go first.',
  'The system prompt is the most powerful lever for shaping model behavior.', 'L0')
c('02-Context-Engineering',
  'What is context engineering?',
  'Designing system prompts, tool prompts, and context structures that shape LLM behavior. Involves understanding how models respond to different structures and iterating based on production data. Core skill of the Model Behavior Engineer.',
  'Not just "writing prompts" — it\'s systematic behavior shaping.', 'L0')
c('02-Context-Engineering',
  'What is chain-of-thought prompting?',
  'Including intermediate reasoning steps or asking the model to "think step by step" before answering. Significantly improves multi-step reasoning performance at the cost of increased latency and tokens.',
  'Accuracy vs. speed tradeoff. Essential for complex reasoning tasks.', 'L2')
c('02-Context-Engineering',
  'What is few-shot prompting?',
  'Providing examples of desired input-output pairs in context before asking the model to perform the task. The model learns from patterns in the examples. Typically 2-5 examples. Placement matters.',
  'Examples as user-assistant turns (format matching) works better than in system prompt.', 'L2')
c('02-Context-Engineering',
  'What is zero-shot prompting?',
  'Giving the model a task description without examples, relying on its training data. Modern LLMs are increasingly capable at zero-shot. COT helps even in zero-shot. Better for simpler tasks.',
  'Zero-shot capability improves with each model generation.', 'L1')
c('02-Context-Engineering',
  'How should you structure a system prompt for best results?',
  'Most important instructions first. Clear sections with headings. Separate rules from context. Be specific and concrete. Avoid contradictions. Structure: Role → Core rules → Output format → Constraints → Context.',
  'Structure determines attention distribution. Good structure = reliable behavior.', 'L3')
c('02-Context-Engineering',
  'What is the persona technique?',
  'Assigning the model a persona (e.g., "senior software engineer at Google") to shape tone, expertise, and response style. Works because the model learned different writing styles for different personas during training.',
  'Persona setting is one of the most effective single-line prompt techniques.', 'L2')
c('02-Context-Engineering',
  'What is a tool prompt?',
  'Defines a function the model can call: name, parameters, description, and when to use it. Enables structured interaction with external systems. Poor tool descriptions cause incorrect tool calls.',
  'Tool design IS context engineering — every tool needs careful description.', 'L1')
c('02-Context-Engineering',
  'What is the "show, don\'t tell" principle?',
  'Instead of saying "be concise," show a concise example. Models respond better to demonstrated output patterns than abstract instructions. Related to few-shot: showing beats telling.',
  'Demonstration is more reliable than description for output format.', 'L3')
c('02-Context-Engineering',
  'How do you handle multi-turn context effectively?',
  'Keep most recent turns in full. Summarize older turns. Use system prompt to remind model of overall goal. Avoid early turns dominating attention. Context windows fill fast in multi-turn.',
  'Summarization strategy is key for multi-turn quality.', 'L2')
c('02-Context-Engineering',
  'What is context compression?',
  'Techniques to reduce token count while preserving essential information: summarization, removing irrelevant content, using shorter synonyms. Necessary for long documents and multi-turn conversations.',
  'Compression is lossy — preserve what matters, discard what doesn\'t.', 'L2')
c('02-Context-Engineering',
  'What is the iteration workflow for prompt improvement?',
  '1. Define the metric. 2. Write initial prompt. 3. Test on edge cases. 4. Analyze failures. 5. Refine. 6. A/B test against baseline. 7. Ship or revert. This loop is the daily work of the MBE.',
  'Eval-first: define how you\'ll measure before you change anything.', 'L3')
c('02-Context-Engineering',
  'Where should you place few-shot examples for best effect?',
  'As actual user-assistant exchange turns (format matching). If in system prompt, place at end of system instructions. Format matching with training data structure improves few-shot effectiveness.',
  'Format matching: align example structure with how the model was trained.', 'L3')
c('02-Context-Engineering',
  'How do you prompt for structured output (JSON)?',
  'Specify exact JSON schema in the prompt. Use tool/function call if available. Consider constrained decoding (grammar-based sampling) for reliability. JSON mode exists in most APIs but requires good prompt engineering.',
  'Tool calls are more reliable than instructing JSON in the prompt.', 'L2')
c('02-Context-Engineering',
  'What is prefix engineering?',
  'Controlling the first few tokens to steer the entire response. Since the model is autoregressive, the first tokens heavily constrain what follows. Example: starting a summary with a structural prefix.',
  'The first token determines the trajectory of the entire response.', 'L3')
c('02-Context-Engineering',
  'What is the difference between explicit and implicit constraints?',
  'Explicit: "Do not mention competitors." Implicit: structuring the prompt so the model naturally avoids competitors. Implicit constraints are harder to design but more robust — they work with training, not against it.',
  'Implicit constraints are harder to design but more reliable in production.', 'L3')
c('02-Context-Engineering',
  'How do you handle contradictory instructions?',
  'Priority: latest > earlier, specific > general, explicit > implicit. Best: remove contradictions by restructuring. Contradictions cause unpredictable behavior as the model tries to satisfy both.',
  'Contradictions are the #1 cause of unpredictable model behavior.', 'L4')
c('02-Context-Engineering',
  'What is the structure principle for system prompt brevity?',
  'Core system prompt: 3 sentences max. Append detailed rules as separate sections. Long system prompts dilute attention. Concise core + structured appendices is better than one long block.',
  'Brevity forces prioritization. What\'s in the first 3 sentences is what matters most.', 'L5')
c('02-Context-Engineering',
  'How do you prompt for creativity without sacrificing correctness?',
  'Low temperature + high top-P: low temp keeps factual, high top-P allows natural phrasing variation. Set persona to "creative but accurate." Accept that more creativity always means more errors.',
  'The creativity-correctness tradeoff is fundamental — you can\'t eliminate it.', 'L3')
c('02-Context-Engineering',
  'What is a jailbreak and how do you guard against it?',
  'A prompt designed to bypass safety constraints. Guards: input filtering, explicit refusal instructions, output moderation, limiting model\'s ability to ignore system instructions. Multi-layered defense.',
  'Prevention: prompt design + input/output guardrails + monitoring.', 'L4')
c('02-Context-Engineering',
  'How do you handle ambiguous user inputs?',
  'Prompt model to ask clarifying questions rather than guessing. "If ambiguous, ask for clarification before proceeding." Guessing wrong erodes trust. A good clarifying question beats a confident wrong answer.',
  'Clarification is better than confident errors.', 'L3')
c('02-Context-Engineering',
  'What is prompt injection?',
  'When user input contains instructions overriding the system prompt. Mitigations: clearly separate user content from instructions, input sanitization, explicit guardrails, instruction hierarchy.',
  'Distinguish: injection (override) vs jailbreak (bypass safety).', 'L4')
c('02-Context-Engineering',
  'How do you design prompts for multi-language support?',
  'Specify language strategy: "Respond in same language as user query." Test with multilingual golden dataset. Not all models handle all languages equally. Claude and GPT-4 are strong across many languages.',
  'Multilingual quality parity should never be assumed — always test.', 'L3')
c('02-Context-Engineering',
  'What temperature do you use for summarization?',
  'Low (0.1-0.3) for factual summaries. Higher (0.5-0.7) for creative/opinion summaries. For production: start low and only increase if output sounds too robotic.',
  'Factual tasks: low temp. Creative tasks: moderate temp.', 'L3')
c('02-Context-Engineering',
  'How do you test a prompt before shipping?',
  '1. Golden dataset run. 2. Edge cases (empty, very long, offensive). 3. A/B test vs current prompt. 4. Latency and cost impact. 5. User feedback in production. Never ship without an eval plan.',
  'Eval-first: prove improvement before shipping.', 'L4')
c('02-Context-Engineering',
  'What is a system prompt version?',
  'A tracked version of a system prompt, like code. Each version has a change log and associated eval results. Essential for debugging regressions and understanding what changed.',
  'Prompt versioning is non-negotiable for production systems.', 'L1')
c('02-Context-Engineering',
  'How do you design prompts for tool selection?',
  'Name tools clearly. Describe WHEN to use each (not just what it does). If tools overlap, specify priority. Test with ambiguous queries. Failures are often caused by vague or overlapping descriptions.',
  'Tool selection failures = vague descriptions. Be specific about when.', 'L2')
c('02-Context-Engineering',
  'What is the persona consistency problem?',
  'When the model breaks character or forgets its persona mid-conversation. Mitigated by reinforcing persona in system prompt and using consistent formatting. More common in longer conversations.',
  'Persona drift increases with conversation length. Reinforcement helps.', 'L4')
c('02-Context-Engineering',
  'How do you handle long lists of rules?',
  'Group related rules under headings. One sentence per rule. Most important first. Bullet points for scanability. Long lists cause the model to forget or average. Prioritize ruthlessly.',
  'If everything is important, nothing is. Prioritize rules strictly.', 'L3')
c('02-Context-Engineering',
  'What is a negative prompt constraint?',
  'Telling the model what NOT to do. "Do not apologize." Less reliable than positive instructions. Models struggle with negation — "do not X" still activates X in attention.',
  'Avoid negative constraints. Use positive instructions instead.', 'L4')
c('02-Context-Engineering',
  'What is the priming effect?',
  'The first examples or instructions in a prompt disproportionately shape behavior for the entire conversation. Like a cognitive anchor. Use intentionally: most important example/instruction first.',
  'First = most influential. Position matters.', 'L2')
c('02-Context-Engineering',
  'How do you design prompts for different user segments?',
  'Conditional logic in system prompt: "If developer → technical. If manager → outcomes." Better: route to different prompts per segment. Single prompt for everyone is usually suboptimal.',
  'Segmentation improves relevance. Routing is the scalable approach.', 'L3')
c('02-Context-Engineering',
  'What is instruction hierarchy?',
  'System instructions > user instructions. Some models (Claude) have built-in hierarchy from RLHF training. Without hierarchy, users can override system instructions.',
  'Instruction hierarchy is the foundation of prompt security.', 'L3')
c('02-Context-Engineering',
  'How do you evaluate a prompt change before full rollout?',
  'Shadow mode: serve new prompt to small user %, log both outputs, show current to users. Compare metrics. Manual review sample. Only ship to 100% when confident. Always have rollback plan.',
  'Shadow mode is the safest way to evaluate at scale.', 'L4')
c('02-Context-Engineering',
  'What is a stop sequence?',
  'A token/string telling the model to stop generating. Essential for structured outputs. Prevents extra text beyond desired response. Common: "\\n\\n", "<|endoftext|>", "[END]"',
  'Stop sequences prevent output bleed in structured generation.', 'L1')

# ── 03-Evals (40 cards) ──
c('03-Evals',
  'What is an LLM eval?',
  'A systematic measurement of model output quality. Includes dataset, metrics, and scoring function. The foundation of "define what good looks like." Without evals, you\'re guessing about quality.',
  'Evals are the measurement foundation of the MBE role.', 'L0')
c('03-Evals',
  'What is a golden dataset?',
  'A curated set of input-output pairs representing ideal behavior. Used as ground truth for automated eval scoring. Needs maintenance — gets stale as product evolves.',
  'Golden datasets need quarterly reviews and updates.', 'L1')
c('03-Evals',
  'What is BLEU score?',
  'Precision-based metric measuring n-gram overlap between generated and reference text. Designed for translation. Ranges 0-1. Not great for creative tasks. Favors short/conservative outputs.',
  'N-gram metrics (BLEU, ROUGE) are limited for open-ended tasks.', 'L1')
c('03-Evals',
  'What is ROUGE score?',
  'Recall-based metric for summarization. ROUGE-L measures longest common subsequence. Better than BLEU for summarization. Still limited correlation with human judgment.',
  'Better than BLEU for summarization, but still misses semantic quality.', 'L1')
c('03-Evals',
  'What is BERTScore?',
  'Embedding-based metric computing cosine similarity between tokens using BERT embeddings. Better correlation with human judgment than n-gram metrics. More expensive but significantly more reliable.',
  'Semantic similarity metrics (BERTScore) beat n-gram overlap metrics.', 'L2')
c('03-Evals',
  'What is LLM-as-a-Judge?',
  'Using one LLM to evaluate another LLM\'s output. The judge receives a rubric and generated text, produces a quality score. Known issues: position bias, verbosity bias, self-enhancement bias.',
  'Powerful but biased. Mitigate by swapping response order and averaging.', 'L2')
c('03-Evals',
  'What is correctness vs. faithfulness?',
  'Correctness: is output factually accurate? Faithfulness: is output grounded in provided context? An answer can be correct (right fact) but unfaithful (not from context). Faithfulness matters more for RAG.',
  'Both dimensions are independent — always eval both.', 'L2')
c('03-Evals',
  'What is the eval design loop?',
  '1. Define "good." 2. Create dataset. 3. Choose metrics. 4. Baseline. 5. Run eval. 6. Analyze failures. 7. Improve dataset. 8. Repeat. The dataset itself needs iteration.',
  'The loop includes improving the eval itself based on what it misses.', 'L3')
c('03-Evals',
  'How do you handle subjective quality dimensions?',
  'LLM-as-a-Judge with detailed rubric. Augment with human eval on sample. Track correlation between automated and human scores. Subjective evals always need human-in-the-loop validation.',
  'Subjective dimensions always need human calibration.', 'L3')
c('03-Evals',
  'What is inter-rater reliability?',
  'Agreement between human raters evaluating same outputs. Measured by Cohen\'s Kappa or agreement %. Low IRR means eval criteria aren\'t clear. Measure before trusting human eval data.',
  'Low IRR = eval criteria need refinement before collecting more data.', 'L2')
c('03-Evals',
  'What is an eval regression?',
  'When a change (prompt update, model swap) decreases quality on one or more eval dimensions. The primary thing evals exist to detect. Every prompt change needs a regression check.',
  'Regression detection is the #1 purpose of evals in production.', 'L1')
c('03-Evals',
  'How do you design A/B tests for prompt changes?',
  '1. Split traffic (50/50 or 90/10). 2. Control = old prompt, test = new. 3. Compare after sufficient sample. 4. Check statistical significance. User satisfaction metrics can take days to stabilize.',
  'Be patient with user satisfaction metrics — they have lag.', 'L3')
c('03-Evals',
  'What is dataset maintenance?',
  'Ongoing process of updating golden datasets to reflect new features, user behaviors, and edge cases. Stale datasets produce false confidence. Schedule quarterly reviews.',
  'Your eval data is a living artifact, not a static resource.', 'L2')
c('03-Evals',
  'What is eval coverage?',
  'The range of scenarios your eval dataset covers. Low coverage = high risk of regressions in untested areas. Map eval coverage against your product\'s feature matrix. Find gaps via production log analysis.',
  'Coverage gaps are where regressions hide.', 'L3')
c('03-Evals',
  'How do you measure output consistency?',
  'Send same input multiple times, measure variation in outputs. High variation on factual queries = problem. Measured with embedding similarity or exact match rate across generations.',
  'Consistency is a quality dimension often overlooked.', 'L2')
c('03-Evals',
  'What is a holdout dataset?',
  'A subset of eval data never used for development, only final validation. Prevents overfitting prompts to eval set. Essential for reliable eval. Analogous to test sets in ML.',
  'If you optimize for your eval set, you need a holdout to detect overfitting.', 'L1')
c('03-Evals',
  'How do you measure latency impact of prompt changes?',
  'Track prompt_tokens + completion_tokens per request. Longer prompts = more latency and cost. Doubling token count halves throughput. Token count should be a monitored metric.',
  'Token count is a leading indicator of latency and cost.', 'L1')
c('03-Evals',
  'What is cost-aware eval?',
  'Evaluating quality relative to cost. A 5% quality improvement costing 10x more tokens may not be worth shipping. Cost per good response is more useful than raw quality score.',
  'Quality without cost context is incomplete.', 'L3')
c('03-Evals',
  'How do you evaluate for safety?',
  'Dataset of known attack patterns (jailbreaks, injections, harmful requests). Run as safety regression suite with every prompt change. Safety evals should block shipping if they fail.',
  'Safety evals are a hard gate, not a soft signal.', 'L4')
c('03-Evals',
  'What is pointwise vs. pairwise eval?',
  'Pointwise: score each output independently (absolute quality). Pairwise: compare two outputs directly (detect improvements). Pairwise is generally more sensitive for A/B testing.',
  'Pairwise for iteration; pointwise for monitoring.', 'L2')
c('03-Evals',
  'How do you build an eval dataset from production data?',
  'Sample production logs randomly. Label for quality. Add specific edge cases from known failures. Ensure coverage across user segments, query types, languages.',
  'Production data is the best source of realistic eval examples.', 'L2')
c('03-Evals',
  'What is a rubric for LLM evaluation?',
  'Detailed scoring guide for each score on each dimension. Example: Tone — 1=offensive, 2=unprofessional, 3=neutral, 4=professional, 5=warm. Necessary for both human eval and LLM-as-a-Judge.',
  'Good rubrics are the difference between reliable and unreliable evals.', 'L1')
c('03-Evals',
  'What is the Lemming problem in LLM-as-a-Judge?',
  'Position bias — judge consistently prefers first or second response regardless of quality. Mitigation: swap response order and average scores. A well-documented failure mode.',
  'Position bias is the most common LLM-as-a-Judge failure.', 'L4')
c('03-Evals',
  'How do you evaluate for hallucination?',
  'Compare generated facts against trusted knowledge base. Use NLI models to check if output is entailed by context. Fine-grained: extract claims from output and verify each one.',
  'Claim extraction + verification is more reliable than end-to-end hallucination scoring.', 'L2')
c('03-Evals',
  'What is the role of human evaluation?',
  'Gold standard for quality. Expensive and slow. Use for: calibrating automated metrics, subjective dimensions, edge case exploration, building golden datasets.',
  'Automated evals are proxies. Human eval is the ground truth.', 'L2')
c('03-Evals',
  'How many eval examples do you need?',
  'Depends on expected effect size. For 5% quality change detection: ~500-1000. For regression detection: ~200 per dimension. Better 100 high-quality than 1000 noisy.',
  'Quality > quantity for eval datasets.', 'L3')
c('03-Evals',
  'What is adversarial eval?',
  'Testing on intentionally difficult inputs to find failure modes. Should be crafted by someone who knows the system\'s likely failure points. Separate from golden dataset. Run periodically.',
  'Adversarial evals find unknown unknowns.', 'L4')
c('03-Evals',
  'How do you measure helpfulness?',
  'Task completion rate, edit distance (how much user changes output), follow-up rate (related subsequent questions). Helpfulness is multi-dimensional — no single metric captures it.',
  'Composite of metrics is better than any single helpfulness score.', 'L3')
c('03-Evals',
  'What is precision-recall in eval context?',
  'Precision: how many flagged issues are real. Recall: how many real issues you catch. For safety: prefer recall (catch all, accept false alarms). For quality: balance both.',
  'Precision-recall tradeoff depends on the dimension being evaluated.', 'L3')
c('03-Evals',
  'What is detection rate?',
  'Percentage of quality issues your system catches before users notice. Target: 90%+ for critical issues. Measured by comparing detected vs user-reported issues.',
  'Detection rate is the ultimate eval effectiveness metric.', 'L2')
c('03-Evals',
  'How do you establish an eval baseline?',
  'Run current system against eval dataset. Record scores for each dimension. Track changes as you iterate. Without baseline, you can\'t measure improvement or regression.',
  'Baseline first, then change. Never change without a baseline.', 'L1')
c('03-Evals',
  'What is eval-first workflow?',
  'Write the eval BEFORE changing the prompt. Ensures: (1) you know what "better" means, (2) you have a baseline, (3) you can objectively measure impact. Opposite of "change first, measure later."',
  'Eval-first is the key discipline separating pros from amateurs.', 'L5')
c('03-Evals',
  'How do you evaluate a new model from a frontier lab?',
  '1. Port golden dataset to new model API. 2. Run all eval dimensions. 3. Benchmark: quality, latency p50/p95, cost, edge cases. 4. Write comparison report. MBE is the bridge between labs and product.',
  'Your evals are a moat — frontier labs can\'t tell you how they\'ll perform on your data.', 'L3')
c('03-Evals',
  'What is eval drift?',
  'When a metric stops correlating with actual quality due to changing user behavior, model behavior, or stale eval data. Requires periodic calibration against human judgment.',
  'Monthly calibration against human judgment catches eval drift.', 'L4')
c('03-Evals',
  'What is a confidence interval in eval scores?',
  'The range within which the true quality score likely falls. Report: "Correctness: 87% ± 3% (95% CI)" not just "87%." Small eval sets produce noisy results.',
  'Confidence intervals prevent false confidence from small samples.', 'L2')
c('03-Evals',
  'How do you aggregate multiple eval dimensions?',
  'Don\'t average — dimensions have different business impact. Use weighted dashboard. Correctness regression blocks shipping; tone issues are less critical. A composite score hides regressions.',
  'A single number obscures more than it reveals.', 'L3')
c('03-Evals',
  'What is a quality scorecard?',
  'Dashboard showing eval scores across all dimensions with trends, regression alerts, and example outputs. The single source of truth for quality. Accessible to both engineering and product stakeholders.',
  'The scorecard is how you make quality visible to the org.', 'L2')
c('03-Evals',
  'What is the eval gap?',
  'Systematic difference between what automated evals measure and what humans perceive. Large eval gap = your metrics aren\'t capturing what matters. Close it by improving metrics and human calibration.',
  'The eval gap is the distance from "measurable" to "meaningful."', 'L4')
c('03-Evals',
  'How do you prioritize which evals to build first?',
  'Start with: most common user pain points, highest-traffic features, areas with past regressions. Risk-based prioritization. Perfect coverage is impossible — focus on 20% covering 80% of impact.',
  'Pareto principle applies to eval coverage too.', 'L5')
c('03-Evals',
  'What is a canary eval?',
  'Small-scale evaluation before full deployment. Test at 1%, 5%, 25%, 100% of traffic. Each step checks for regressions. Essential for catching bad changes before broad impact.',
  'Incremental rollout with eval gates at each step.', 'L2')

# ── 04-Observability (25 cards) ──
c('04-Observability',
  'What is an LLM trace?',
  'A record of a single LLM request-response cycle: input tokens, output tokens, timestamps, latency, model, metadata. The fundamental unit of production observability. Enables debugging individual bad outputs.',
  'Traces connect aggregate metrics to individual requests.', 'L0')
c('04-Observability',
  'What is a span in observability?',
  'A timed operation within a trace (e.g., "prompt construction," "LLM call," "output parsing"). Spans form the trace\'s timeline and help pinpoint where latency or errors originate.',
  'Span-level granularity is essential for performance debugging.', 'L1')
c('04-Observability',
  'What is user feedback signal?',
  'User actions indicating quality: thumbs up/down, edits to output, rephrased queries, closing without copying, follow-up questions. Implicit signals (edits) are often more reliable than explicit (thumbs).',
  'Implicit feedback is higher volume and often more honest.', 'L2')
c('04-Observability',
  'What is the edit rate metric?',
  'Percentage of AI outputs users edit before using. High edit rate = low quality. Track per feature, per prompt version. A leading indicator of dissatisfaction that users won\'t explicitly report.',
  'Edit rate catches dissatisfaction that thumbs-up/down misses.', 'L1')
c('04-Observability',
  'How do you track LLM latency?',
  'P50, P95, P99 latency per request. Separate first token latency (TTFT) and total generation time. Latency increases with output length. Latency regressions often hurt more than quality regressions.',
  'TTFT (time to first token) is the user-perceived latency.', 'L1')
c('04-Observability',
  'What is cost tracking?',
  'Tracking tokens (input + output) per request, cost per request, cost per user. Enables prompt optimization and model selection. Cost is a first-class concern alongside quality.',
  'Cost per high-quality response is the most actionable metric.', 'L1')
c('04-Observability',
  'What is error analysis?',
  'Systematically categorizing failures: hallucination, refusal, off-topic, formatting error, etc. Identifying patterns to inform prompt improvements. Fix the pattern, not individual errors.',
  'Pattern-level fixes beat case-by-case fixes every time.', 'L4')
c('04-Observability',
  'What is data drift in LLM production?',
  'When the distribution of user queries changes over time, making prompts and evals less effective. New features, seasons, and user base evolution cause drift. Monitor query distribution periodically.',
  'Your eval dataset must evolve with your user base.', 'L3')
c('04-Observability',
  'How do you set up quality alerting?',
  'Monitor key metrics (thumbs-down rate, edit rate, latency P95). Set thresholds based on historical baselines (e.g., 2 standard deviations from mean). Too many alerts cause fatigue — focus on 3-5 key metrics.',
  'Alert on the metrics that correlate with user retention.', 'L2')
c('04-Observability',
  'What is a quality incident?',
  'A measurable quality degradation affecting significant users. Requires investigation, RCA, and fix. Treat like production outages: severity levels, postmortems, SLIs.',
  'Quality incidents are production incidents for AI products.', 'L2')
c('04-Observability',
  'How do you correlate user feedback with specific outputs?',
  'Log a unique request ID with every output. When user gives feedback, log that ID. Trace from feedback back to the exact prompt, model, and context used at that moment.',
  'Request ID correlation is the foundation of production debugging.', 'L2')
c('04-Observability',
  'What is shadow mode?',
  'Running new prompt/model in parallel with current one, logging both but only showing current to users. Enables before/after comparison without user impact. Safest way to evaluate at scale.',
  'Shadow mode = A/B testing without user-facing risk.', 'L2')
c('04-Observability',
  'What is the copy rate metric?',
  'Percentage of users who copy AI output without modifying. High = high quality. Low copy + low edit = output is ignored. A proxy for satisfaction without requiring explicit feedback.',
  'Copy rate captures implicit approval.', 'L1')
c('04-Observability',
  'What is the regenerate rate metric?',
  'How often users regenerate the AI response. High rate = low first-attempt quality. Direct signal the model isn\'t getting it right the first time.',
  'Regenerate rate is a direct dissatisfaction signal.', 'L1')
c('04-Observability',
  'How do you build a feedback collection system?',
  'Thumbs up/down on every response. Optional comment field. Track per feature, per prompt version, per model. Make it frictionless — the easier to give feedback, the more signal you get.',
  'Frictionless feedback generates 10x more signal than multi-step forms.', 'L1')
c('04-Observability',
  'What is session-level quality analysis?',
  'Analyzing the entire user-AI interaction (multiple turns) rather than individual requests. A bad early turn can cascade. Session-level metrics better capture satisfaction than request-level.',
  'Session quality is greater than the sum of individual response qualities.', 'L2')
c('04-Observability',
  'What is the silent failure problem?',
  'When the model produces plausible-looking but wrong output and the user doesn\'t notice or report it. The most dangerous quality issues. Mitigated by proactive eval, fact-checking, downstream monitoring.',
  'If nobody reports it, does it make a sound? Yes — and it erodes trust silently.', 'L4')
c('04-Observability',
  'How do you detect prompt injection in production?',
  'Monitor for unusual input patterns: very long inputs, repeated instructions, known templates. Use input classifiers to flag suspicious queries. Input guardrails complement prompt design.',
  'Input monitoring is a detection layer, not a prevention layer.', 'L4')
c('04-Observability',
  'What is the log analysis workflow?',
  '1. Identify quality issue (metrics or user report). 2. Query logs for related requests. 3. Sample and review outputs. 4. Categorize failure modes. 5. Prioritize fixes.',
  'Log analysis is the MBE\'s primary debugging tool.', 'L2')
c('04-Observability',
  'How do you track per-model performance in multi-model systems?',
  'Log which model handled each request. Track quality metrics per model. Use data to decide which model is best for which task. Different models excel on different dimensions.',
  'Multi-model routing requires per-model observability.', 'L2')
c('04-Observability',
  'What is a quality SLI?',
  'Service Level Indicator for quality. Examples: p95 latency < 500ms, thumbs-down rate < 2%, edit rate < 10%. Specific, measurable, and actionable. Defines the quality bar.',
  'Without SLIs, quality is subjective.', 'L1')
c('04-Observability',
  'What is a quality SLO?',
  'Service Level Objective: target value for an SLI over a time window. Example: "99% of requests have thumbs-down < 2% over 30 days." Creates accountability.',
  'SLOs prevent infinite scope on quality — they define "good enough."', 'L1')
c('04-Observability',
  'How do you handle a quality regression incident?',
  '1. Verify regression (confirm metrics). 2. Find change that caused it. 3. Rollback or fix. 4. Confirm resolution. 5. Postmortem: why? What was the eval gap? Speed matters — every minute affects users.',
  'Response speed is as important as fix quality for production incidents.', 'L4')
c('04-Observability',
  'What is the difference between a metric and a signal?',
  'A metric is a measurement (thumbs-down = 3.2%). A signal is a metric that correlates with user satisfaction and drives decisions. Not all metrics are signals. Find the ones that correlate with retention.',
  'Signal > metric. Correlation with user outcomes is what makes a metric useful.', 'L3')
c('04-Observability',
  'What is trace-first debugging?',
  'Starting every quality investigation by examining actual request traces (input, output, metadata) before looking at aggregated metrics. Traces reveal the "why" that metrics miss.',
  'Metrics tell you something is wrong. Traces tell you what\'s wrong.', 'L2')

# ── 05-Model-Strategy (25 cards) ──
c('05-Model-Strategy',
  'What is MMLU?',
  'Massive Multitask Language Understanding — 57 subjects (STEM, humanities, social sciences). Tests knowledge and reasoning across domains. Model scores are a proxy for general capability.',
  'General capability benchmark, not necessarily predictive of product-specific quality.', 'L0')
c('05-Model-Strategy',
  'What is HumanEval?',
  'Benchmark for code generation: 164 hand-written programming problems. Tests whether the model can correctly synthesize function implementations. Measured by pass@1 and pass@k.',
  'Code-specific benchmark. Not all models excel equally at code.', 'L0')
c('05-Model-Strategy',
  'What is the quality-latency-cost tradeoff?',
  'Better quality models are typically larger, slower, and more expensive. The MBE\'s job: find the optimal point for each use case. Rarely does one model dominate all three dimensions.',
  'Every model decision is a three-dimensional tradeoff.', 'L3')
c('05-Model-Strategy',
  'How do you evaluate a new model release?',
  '1. Port golden dataset. 2. Run all eval dimensions. 3. Benchmark latency and cost. 4. Test edge cases. 5. Shadow mode test. 6. Write comparison report with recommendation.',
  'Start with the dimensions that matter most for your product.', 'L3')
c('05-Model-Strategy',
  'What is model selection criteria?',
  'Framework for choosing between models: quality on your evals, latency, cost, context window, safety profile, API reliability. General benchmarks are less useful than your own eval scores.',
  'Your evals > public benchmarks for model selection.', 'L3')
c('05-Model-Strategy',
  'What is the benchmark-to-product gap?',
  'Difference between a model\'s performance on public benchmarks vs. your specific use case. A model can rank highly on MMLU but perform poorly on your summarization task. Always eval on your data.',
  'Benchmark-to-product gap is why you must eval on your own data.', 'L4')
c('05-Model-Strategy',
  'What is edge case testing for models?',
  'Testing on unusual, extreme, or adversarial inputs not in your standard dataset: very long, empty, offensive, multilingual. Edge cases are where models differ most — frontier models converge on standard cases.',
  'Edge cases reveal differences that standard evals miss.', 'L3')
c('05-Model-Strategy',
  'How do you compare models on safety?',
  'Run the same adversarial safety dataset across all candidate models. Compare refusal rates, harmful output rates, jailbreak vulnerability. Safety profiles vary significantly between models.',
  'Safety is an independent axis from capability.', 'L3')
c('05-Model-Strategy',
  'What is the latency budget?',
  'Maximum acceptable response time for a feature. Determines feasible models. Chatbot: ~2 seconds. Writing assistant: ~5 seconds. Latency budget constrains model selection more than cost.',
  'Latency budget is often the binding constraint in model selection.', 'L2')
c('05-Model-Strategy',
  'What is a model deprecation plan?',
  'Strategy for phasing out an older model: identify impacted features, re-eval on new model, shadow test, migrate traffic, monitor post-migration. Deprecate proactively to reduce maintenance burden.',
  'Don\'t let old models accumulate — deprecate with a plan.', 'L3')
c('05-Model-Strategy',
  'What is multi-model routing?',
  'Sending different requests to different models based on task complexity. Simple queries → fast/cheap model. Complex queries → slower/better model. Requires quality-based routing classifier.',
  'Multi-model routing is the most effective cost optimization strategy.', 'L5')
c('05-Model-Strategy',
  'How do you measure model progress over time?',
  'Track eval scores for each model version. Compare to baselines. Note which dimensions improved or regressed. Model releases are unpredictable — evals are the only way to measure actual progress.',
  'Model releases are a black box. Your evals are the measurement tool.', 'L2')
c('05-Model-Strategy',
  'What is the "vibe shift" in model updates?',
  'When a new model version changes style/tone/personality even if raw benchmark scores are similar. Users may perceive the model as "different" even if it\'s "better" on metrics.',
  'Qualitative eval catches vibe shifts that metrics miss.', 'L4')
c('05-Model-Strategy',
  'What is cost per good response?',
  'Total cost of all responses (including retries) divided by number of high-quality responses. Accounts for cheaper models needing more retries. Better metric than cost per token for business decisions.',
  'Cost per good response > cost per token for business decisions.', 'L3')
c('05-Model-Strategy',
  'How do you decide between Claude and GPT?',
  'A/B test on your specific use case. Consider: context window, structured output reliability, safety profile, latency, cost, specialized capabilities. The "right" model changes every quarter.',
  'Don\'t have a permanent favorite. Re-evaluate with each major release.', 'L5')
c('05-Model-Strategy',
  'What is the temperature-sampling tradeoff for production?',
  'Higher temp = more creative but less consistent. For production: start at low temp (0-0.3) and only increase if output sounds too robotic. Deterministic outputs are easier to test and debug.',
  'Low temp by default. Higher temp only when creativity is the goal.', 'L3')
c('05-Model-Strategy',
  'How do you handle model API outages?',
  'Build fallback strategy: route to alternative model, serve cached responses, gracefully degrade. Each feature needs a fallback tier. Never depend on a single model provider.',
  'Single-provider dependency is a production risk.', 'L4')
c('05-Model-Strategy',
  'What is a model evaluation matrix?',
  'Table with models as rows and eval dimensions as columns. Each cell shows score. Enables apples-to-apples comparison. Update with every new model release. Share with stakeholders.',
  'The evaluation matrix is the artifact that drives model strategy decisions.', 'L2')
c('05-Model-Strategy',
  'What is the moat question in model strategy?',
  'If all frontier models converge in capability (commoditization), what is your competitive advantage? Answer: prompt/context engineering, eval infrastructure, user understanding, iteration speed.',
  'The model is a commodity. Your understanding of your users is the moat.', 'L6')
c('05-Model-Strategy',
  'How do you benchmark multilingual capability?',
  'Run eval datasets in all target languages. Check quality parity across languages. Does prompt translation cost work? Multilingual parity varies enormously between models and versions.',
  'Multilingual quality parity cannot be assumed — it must be tested.', 'L3')
c('05-Model-Strategy',
  'What is a model behavior regression?',
  'When a new model version performs worse than the previous on a specific dimension. Common with major version changes that rebalance training data. Why you must re-eval every dimension on every update.',
  'Regression in one dimension can happen even if overall scores improve.', 'L2')
c('05-Model-Strategy',
  'How do you measure common sense in a model?',
  'Create test cases requiring simple real-world reasoning. Example: "I put hot coffee in the fridge. Is it cold after 20 minutes?" Models still fail at basic common sense despite high benchmark scores.',
  'Common sense is a persistent gap for even the best models.', 'L4')
c('05-Model-Strategy',
  'What is a model card?',
  'Document describing the model\'s intended use, training data, limitations, and eval results. Essential for informed model selection. Read model cards before evaluating — they highlight likely failure modes.',
  'Model cards are the manufacturer\'s disclosure for ML models.', 'L1')
c('05-Model-Strategy',
  'What is a model comparison report?',
  'Structured document comparing candidate models across eval dimensions, latency, cost, and qualitative review. Includes recommendation with evidence. Drives model strategy decisions.',
  'The recommendation should include the "why" — not just the "what."', 'L2')
c('05-Model-Strategy',
  'How do you evaluate model reasoning?',
  'Use multi-step reasoning tasks: math word problems, logic puzzles, COT prompts. Check if reasoning chain is correct, not just final answer. Many models get the right answer for the wrong reason.',
  'Process > outcome for reasoning eval. Check the chain, not just the result.', 'L3')

# ── 06-Production-Quality (25 cards) ──
c('06-Production-Quality',
  'What is a hallucination?',
  'When the model generates plausible-sounding but factually incorrect information. A probabilistic byproduct of next-token prediction, not bad intent. More common on numeric facts, recent events, niche topics.',
  'Hallucination is a statistical inevitability, not a bug — it must be managed.', 'L0')
c('06-Production-Quality',
  'How do you detect hallucinations in production?',
  'Claim extraction → fact-checking against knowledge base. Use NLI models. Track hallucination rate per feature. No method is perfect — defense in depth: detection + mitigation + user feedback.',
  'Defense in depth: detect, mitigate, and learn from every hallucination.', 'L2')
c('06-Production-Quality',
  'What is a grounding strategy?',
  'Techniques to make the model stick to provided context: instruct to use only given info, cite sources, say "I don\'t know" when unsure. Grounding is the primary defense against hallucination in RAG systems.',
  'Grounding transforms general knowledge into context-anchored responses.', 'L2')
c('06-Production-Quality',
  'What is a safety guardrail?',
  'A system monitoring model inputs and outputs for harmful content. Can be pre-processing (input filter) or post-processing (output filter). Last line of defense — don\'t rely on it alone.',
  'Guardrails catch what prompt design misses. Both are needed.', 'L1')
c('06-Production-Quality',
  'How do you handle ambiguous user inputs in production?',
  'Train the model to ask clarifying questions. Log ambiguous inputs for analysis. If can\'t clarify, provide default safe response. Ambiguous inputs are a major source of quality failures.',
  'Clarification > guessing for ambiguous inputs.', 'L3')
c('06-Production-Quality',
  'What is a refusal strategy?',
  'How the model handles requests it shouldn\'t fulfill: harmful, out-of-scope, missing info. Good refusals are polite, specific about why, and suggest alternatives.',
  'A good refusal preserves user trust even while saying no.', 'L2')
c('06-Production-Quality',
  'How do you handle multi-language quality?',
  'Verify quality parity across languages. Some models are English-primary and perform worse elsewhere. Never assume English-quality translates. Eval in every supported language.',
  'English eval ≠ multilingual eval. Test each language separately.', 'L3')
c('06-Production-Quality',
  'What is a quality incident response process?',
  '1. Detect (alert or report). 2. Triage (severity + impact). 3. Investigate (RCA). 4. Mitigate (rollback/fix). 5. Communicate (internal + external). 6. Postmortem.',
  'Detection speed is the most important factor in user impact.', 'L2')
c('06-Production-Quality',
  'What is severity classification?',
  'P0: widespread harmful/incorrect. P1: significant feature degradation. P2: minor degradation. P3: cosmetic. P4: nice-to-have. Drives prioritization and response speed.',
  'P0 means "stop everything and fix this now."', 'L1')
c('06-Production-Quality',
  'How do you build a quality dashboard?',
  'Top-level: thumbs rate, edit rate, latency, cost. Per-feature drill-down: eval scores, regression alerts, failure modes. Time-series: trends. Keep it simple and actionable.',
  'A dashboard nobody looks at is worse than no dashboard. Keep it actionable.', 'L2')
c('06-Production-Quality',
  'What is a quality budget?',
  'Allocating acceptable quality thresholds per feature. Critical features (medical info) get tighter thresholds than creative (email drafting). One-size-fits-all is too strict for some, too loose for others.',
  'Quality budget = per-feature SLOs.', 'L3')
c('06-Production-Quality',
  'How do you run an effective postmortem?',
  '1. Timeline. 2. Impact. 3. Root cause. 4. Gaps: why didn\'t eval catch it? 5. Action items: prevent recurrence. Blameless: focus on system gaps, not individual mistakes.',
  'Blameless postmortems produce better fixes than blame-oriented ones.', 'L2')
c('06-Production-Quality',
  'What is proactive quality monitoring?',
  'Monitoring leading indicators (model uncertainty, response embedding drift) before users see bad outputs. Catches issues nobody has reported yet.',
  'Proactive monitoring catches issues in the "unknown unknowns" category.', 'L3')
c('06-Production-Quality',
  'How do you prioritize quality improvements?',
  'Impact × Severity × Frequency. Fix high-impact, high-frequency, high-severity first. Add Effort dimension to find quick wins: high impact with low effort.',
  'RICE framework (Reach, Impact, Confidence, Effort) adapted for quality.', 'L3')
c('06-Production-Quality',
  'What is the regression-first principle?',
  'When introducing new features/models, prioritize preventing regressions in existing functionality over new capabilities. Users notice regressions before new features.',
  'Reliability beats new features for user trust.', 'L5')
c('06-Production-Quality',
  'How do you test for model bias?',
  'Create eval datasets with demographic variations (names, genders, ethnicities). Check consistent quality across groups. Measure differential performance. Bias can be subtle: different tone, recommendations.',
  'Bias detection requires intentional dataset design, not generic evals.', 'L4')
c('06-Production-Quality',
  'What is a canary deployment for prompts?',
  'Roll out prompt change to small user % (1%), monitor metrics, gradually increase to 100% if no regressions. Essential for catching bad changes before broad impact.',
  'Canary deployment is the safest prompt rollout strategy.', 'L1')
c('06-Production-Quality',
  'How do you handle user-reported quality issues?',
  '1. Collect: make reporting easy. 2. Triage: categorize. 3. Investigate: RCA via traces. 4. Fix: prompt/model change. 5. Verify: did fix work? 6. Close: communicate with user.',
  'User reports are the most valuable quality signal. Respond to every one.', 'L2')
c('06-Production-Quality',
  'What is a regression suite?',
  'Fixed set of eval tests run before every prompt change or model deployment. Ensures core functionality isn\'t broken. Should run in CI/CD and block bad changes from shipping.',
  'A regression suite enforces quality gates automatically.', 'L2')
c('06-Production-Quality',
  'What is the top-N metric pattern?',
  'For features producing multiple outputs (search, suggestions): evaluate if correct answer is in top N. More forgiving than exact match. Better captures user browsing experience.',
  'Top-N eval matches user behavior better than exact match for browse features.', 'L2')
c('06-Production-Quality',
  'How do you scale quality as features multiply?',
  'Shared eval infrastructure. Per-feature golden datasets on shared platform. Automated regression testing. Invest in monitoring before adding features. Quality needs infrastructure to scale.',
  'Without infrastructure, quality doesn\'t scale — it drowns.', 'L5')
c('06-Production-Quality',
  'What is the last mile problem in AI quality?',
  'A model can be 99% correct overall but fail on the 1% that matters most to specific users. The last mile is where prompt engineering and context strategy add the most value.',
  'Generic models excel at the first 99%. Context engineering wins the last 1%.', 'L4')
c('06-Production-Quality',
  'What is a quality runbook?',
  'Documented procedure for responding to common quality issues: detection criteria, investigation steps, fix procedures, escalation paths. Reduces mean-time-to-resolve.',
  'Runbooks turn incident response from reactive to systematic.', 'L2')
c('06-Production-Quality',
  'How do you handle output toxicity?',
  'Use output moderation classifiers. Block toxic outputs. Log for analysis. Train prompt to avoid toxic responses. No model is immune — defense in depth is essential.',
  'Toxicity prevention requires both prompt design and output filtering.', 'L1')
c('06-Production-Quality',
  'What is a quality review board?',
  'Cross-functional group (eng, product, design, T&S) reviewing prompt/model changes before shipping. Catches issues automated evals miss. More relevant for high-risk features.',
  'Human review catches what automated evals miss. Use both.', 'L3')

# ── 07-Communication (20 cards) ──
c('07-Communication',
  'How do you write a quality report?',
  '1. Executive summary (one paragraph). 2. Current status: key metrics vs targets. 3. Trends (charts). 4. Recent changes and impact. 5. Top issues and action items. Tailor depth to audience.',
  'Execs get the summary. Engineers get the details.', 'L2')
c('07-Communication',
  'What is the severity × frequency matrix?',
  '2x2 grid: Severity (minor/major/critical) × Frequency (rare/occasional/frequent). High-severity, high-frequency = fix first. Quick visual for stakeholder priority communication.',
  'The matrix makes abstract priorities concrete and visible.', 'L2')
c('07-Communication',
  'How do you communicate a quality regression to stakeholders?',
  '1. Impact: what\'s affected and how many users. 2. Evidence: before/after metrics. 3. Cause: what change caused it. 4. Fix: what\'s being done and ETA. Bad news early builds trust.',
  'Bad news delayed is worse than bad news delivered promptly.', 'L3')
c('07-Communication',
  'Who are the stakeholders for the MBE role?',
  'Product managers (priorities), engineering (implementation), design (UX), data science (analysis), trust & safety (risk), executive leadership (strategy). Each needs different information granularity.',
  'One message doesn\'t fit all. Tailor communication to each stakeholder.', 'L0')
c('07-Communication',
  'How do you write an effective postmortem?',
  '1. Title and date. 2. Incident summary (3 sentences). 3. Timeline. 4. Impact. 5. Root cause. 6. What went well. 7. What went wrong. 8. Action items with owners. 9. Lessons learned. Blameless.',
  'Blameless postmortems produce systemic fixes, not scapegoats.', 'L2')
c('07-Communication',
  'What is the "voice of quality" in product meetings?',
  'Representing the user perspective: "This change improves latency but causes 5% correctness regression. Here\'s the tradeoff." The MBE advocates for user experience, not just metrics.',
  'You are the user\'s voice in rooms where users aren\'t present.', 'L3')
c('07-Communication',
  'How do you resolve quality priority disagreements?',
  'Use data: "Here\'s the quality cost of existing issues vs. the benefit of the new feature. Let\'s decide based on data." Without data, the loudest voice wins. With data, the truth wins.',
  'Data transforms opinion debates into evidence-based decisions.', 'L3')
c('07-Communication',
  'What is the RICE framework?',
  'Reach × Impact × Confidence / Effort. Score = (R × I × C) / E. Used for prioritization. Adaptable for quality decisions by adjusting the confidence factor.',
  'RICE makes prioritization transparent and debatable.', 'L2')
c('07-Communication',
  'How do you present eval results to non-technical stakeholders?',
  'Focus on user impact: "This change improves first-attempt success rate by 12%." Avoid: "BERTScore went up by 0.03." Translate metrics into user stories.',
  'Execs care about user experience, not metric values. Translate accordingly.', 'L3')
c('07-Communication',
  'What is a quality newsletter?',
  'Regular (weekly/biweekly) update on quality metrics, recent changes, and upcoming work. Builds visibility and accountability. Short and consistent beats thorough and irregular.',
  'Consistency builds habits. A regular newsletter creates quality consciousness.', 'L2')
c('07-Communication',
  'How do you handle competing priorities across teams?',
  'Surface tradeoffs clearly: "Engineering wants to ship early. Quality needs 2 more eval days. Cost of shipping early = X regressions. Let\'s decide together." Make tradeoffs visible, don\'t make final call.',
  'Your role is to illuminate tradeoffs, not to dictate decisions.', 'L3')
c('07-Communication',
  'What is a quality SLA?',
  'Documented commitment to stakeholders: "Summarization correctness >= 95% on golden dataset." Creates accountability and clear expectations. Violations trigger escalation.',
  'SLAs turn quality from aspiration to obligation.', 'L2')
c('07-Communication',
  'How do you build cross-functional relationships for quality?',
  '1. Understand each team\'s goals. 2. Show how quality helps them. 3. Be collaborative, not prescriptive. 4. Share credit. 5. Be transparent. Quality is everyone\'s responsibility; you\'re the catalyst.',
  'You can\'t mandate quality cross-functionally. You can only enable it.', 'L3')
c('07-Communication',
  'What is the say-do ratio?',
  'Promises made vs. promises kept. High say-do builds trust. If you say you\'ll fix an issue, do it — or communicate why you can\'t. Trust is the currency of cross-functional work.',
  'Trust is earned in drops and lost in buckets. Maintain your say-do ratio.', 'L2')
c('07-Communication',
  'What is a feature launch quality checklist?',
  '1. Golden dataset exists. 2. Eval baseline measured. 3. Regression suite passes. 4. Latency/cost within budget. 5. Monitoring in place. 6. Rollback plan documented. 7. Stakeholder sign-off.',
  'A launch checklist prevents quality from being an afterthought.', 'L2')
c('07-Communication',
  'What is a quality champion?',
  'Someone on each product team responsible for quality in their team\'s work. Works with MBE to maintain standards. You can\'t be everywhere — quality champions scale your impact.',
  'Quality champions turn one MBE into an org-wide quality culture.', 'L5')
c('07-Communication',
  'How do you make quality visible?',
  'Dashboards, regular reviews, launch quality gates, incident-driven improvements, celebrating quality wins. What gets measured gets managed. What gets celebrated gets prioritized.',
  'Visibility drives prioritization. Celebrate quality wins publicly.', 'L3')
c('07-Communication',
  'What is the difference between quality control and quality assurance?',
  'QC: catching issues (testing, monitoring, eval). QA: preventing issues (process, design, training). MBE does both. Shift left: catch issues earlier in development.',
  'Prevention (QA) is cheaper than detection (QC). Push left.', 'L2')
c('07-Communication',
  'How do you handle a stakeholder who wants to ship despite quality issues?',
  '1. Document known issues. 2. State expected user impact. 3. Propose mitigation (canary, monitoring, fast rollback). 4. Get decision in writing. 5. Ship with improvement timeline.',
  'Your job is to make risk visible, not to block shipping.', 'L3')
c('07-Communication',
  'What is a quality OKR?',
  'Objective and Key Result for quality. Example: Objective: "Deliver reliable AI writing assistance." KRs: "Reduce edit rate from 15% to 10% by Q3." Aligns org around quality goals.',
  'OKRs make quality a shared goal, not just the MBE\'s concern.', 'L2')

# ── Save ──
output_path = 'Notion_Model_Behavior_Engineer_Z2H.apkg'
genanki.Package(decks_list).write_to_file(output_path)
print(f'✅ Built: {output_path}')

# Count cards
cnt = sum(len(d.notes) for d in decks_list)
print(f'📝 Cards: {cnt}')
print('📂 Subdecks:')
for d in sorted(decks_list, key=lambda x: x.name):
    print(f'   {d.name}')
