# Notion Model Behavior Engineer — Resources

## Knowledge

### LLM Architecture & Behavior

- [Paper: "Attention Is All You Need" — Vaswani et al. 2017](https://arxiv.org/abs/1706.03762)
  The transformer paper. **Use for**: understanding the architecture that every frontier model is built on.
- [Blog: "What Is a Transformer?" — Lilian Weng](https://lilianweng.github.io/posts/2023-01-27-the-transformer-family/)
  **Use for**: comprehensive but readable transformer explainer.
- [Blog: "The GPT-3 Architecture" — Jay Mody](https://jaykmody.com/blog/gpt-from-scratch/)
  **Use for**: grounded understanding of how GPT actually generates tokens.

### Prompt Engineering & Context Strategies

- [Guide: "Prompt Engineering Guide" — DAIR.AI](https://www.promptingguide.ai/)
  **Use for**: catalog of techniques — few-shot, chain-of-thought, tree-of-thought, etc.
- [Paper: "Chain-of-Thought Prompting Elicits Reasoning" — Wei et al. 2022](https://arxiv.org/abs/2201.11903)
  **Use for**: understanding the most impactful prompt technique.
- [Blog: "System Prompts: How to Control AI Behavior" — Anthropic](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/system-prompts)
  **Use for**: official guidance on system prompt design.
- [Paper: "The Power of Scale for Parameter-Efficient Prompt Tuning" — Lester et al. 2021](https://arxiv.org/abs/2104.08691)
  **Use for**: understanding the connection between prompt design and model tuning.

### Evaluation & Measurement

- [Blog: "Eval Frameworks for LLM Apps" — Arize AI](https://arize.com/blog/llm-evaluation-framework/)
  **Use for**: landscape of eval approaches — correctness, faithfulness, relevance, etc.
- [Framework: Braintrust (braintrust.dev)](https://www.braintrust.dev/docs)
  **Use for**: the eval platform Notion explicitly mentions in the JD.
- [Paper: "Holistic Evaluation of Language Models" — Liang et al. 2022 (HELM)](https://arxiv.org/abs/2211.09110)
  **Use for**: comprehensive eval methodology — scenarios, metrics, tradeoffs.
- [Paper: "Judging LLM-as-a-Judge" — Zheng et al. 2023](https://arxiv.org/abs/2308.16793)
  **Use for**: understanding when to use LLMs for evaluation vs. humans vs. automated metrics.
- [Blog: "Building a LLM Eval System" — Hamel Husain](https://hamel.dev/blog/posts/evals/)
  **Use for**: practical, hands-on guide to building eval pipelines.

### Production AI Observability

- [Blog: "LLM Observability" — Weights & Biases](https://wandb.ai/site/llm-monitoring)
  **Use for**: production logging, tracing, monitoring.
- [Blog: "Debugging LLM Applications" — LangSmith](https://docs.smith.langchain.com/)
  **Use for**: tracing, debugging, and analyzing LLM calls in production.
- [Paper: "Data Feedback Loops in ML" — Rakova et al. 2022](https://arxiv.org/abs/2205.07517)
  **Use for**: understanding how production data shapes model behavior (directly relevant to the role).

### Model Strategy & Frontier Labs

- [Blog: "On the Dangers of Stochastic Parrots" — Bender et al. 2021](https://dl.acm.org/doi/10.1145/3442188.3445922)
  **Use for**: understanding the limitations and risks that matter when evaluating models.
- [Report: "GPT-4 Technical Report" — OpenAI 2023](https://arxiv.org/abs/2303.08774)
  **Use for**: understanding how frontier labs evaluate and report capabilities.
- [Report: "Claude Model Card" — Anthropic](https://anthropic.com/research/claude-model-card)
  **Use for**: another frontier lab's evaluation methodology.
- [Blog: "MMLU, HumanEval, and Other Benchmarks — What They Actually Measure"](https://crfm.stanford.edu/2023/05/08/helm-lite.html)
  **Use for**: reading between the lines of benchmark results.

### Communication & Product Thinking

- [Book: *Cracking the PM Interview* — Gayle Laakmann McDowell](https://www.amazon.com/Cracking-PM-Interview-Product-Management/dp/0990657862)
  **Use for**: cross-functional communication, prioritization frameworks, stakeholder management.
- [Blog: "How to Write an Effective Postmortem" — Atlassian](https://www.atlassian.com/incident-management/postmortem)
  **Use for**: owning the quality narrative — severity, frequency, root cause.

## Wisdom (Communities)

- [r/LocalLLaMA](https://reddit.com/r/LocalLLaMA)
  **Use for**: hands-on LLM discussion, practical eval experience.
- [LM Arena / Chatbot Arena](https://chat.lmsys.org/)
  **Use for**: seeing how frontier models compare head-to-head — experience you can cite.
- [Anthropic Discord / OpenAI Community](https://community.openai.com/)
  **Use for**: prompt engineering discussions and troubleshooting.
- [Braintrust Community Slack](https://braintrust.dev/)
  **Use for**: eval platform discussions — directly relevant to the role.

## Gaps

- No consolidated resource on "context strategy design" — will need to synthesize from prompt engineering guides, system prompt docs, and production experience.
- No specific playbook for the eval loop at Notion's scale (millions of users). Will need to infer from public talks and blog posts.
