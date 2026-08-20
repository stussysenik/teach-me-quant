# EquiLibre Junior Research Scientist — Resources

## Knowledge

### Reinforcement Learning

- [Book: *Reinforcement Learning: An Introduction* — Sutton & Barto (2nd ed)](http://incompleteideas.net/book/the-book-2nd.html)
  The canonical textbook. Covers everything from multi-armed bandits to policy gradients, value iteration, TD learning. **Use for**: any RL concept that needs a rigorous derivation.
- [Lectures: *CS285 Deep Reinforcement Learning* — Sergey Levine (UC Berkeley)](https://rail.eecs.berkeley.edu/deeprlcourse/)
  Modern deep RL taught by one of the leading researchers. **Use for**: policy gradients, actor-critic, model-based RL, and practical implementation details.
- [Blog/Code: *Spinning Up in Deep RL* — OpenAI](https://spinningup.openai.com/)
  Clean implementations of PPO, SAC, DDPG, TD3 with mathematical introductions. **Use for**: first code implementation of each algorithm.
- [Paper: "Mastering the Game of Go with Deep Neural Networks and Tree Search" (AlphaGo) — Silver et al., Nature 2016](https://www.nature.com/articles/nature16961)
  The canonical example of MCTS + RL at scale. **Use for**: understanding how RL + search generalizes from games to any sequential decision problem.
- [Paper: "No-Regret Learning and the 2019 Poker AI" — Brown & Sandholm, Science 2019 (Pluribus)](https://science.sciencemag.org/content/365/6456/885)
  CFR + abstraction at superhuman level. **Use for**: understanding how game-theoretic RL works in imperfect-information settings — directly relevant to markets.

### Algorithmic Game Theory & Poker

- [Book: *Multiagent Systems* — Shoham & Leyton-Brown (free online)](http://www.masfoundations.org/)
  Chapters on game theory and mechanism design. **Use for**: formal definitions of Nash equilibrium, extensive-form games, Bayesian games.
- [Paper: "Regret Minimization in Games" — Neller & Lanctot](http://modelai.gettysburg.edu/2013/cfr/cfr.pdf)
  Pedagogical introduction to CFR with code. **Use for**: implementing CFR from scratch — the single most important algorithm connecting poker AI to quant finance.
- [Tutorial: *Counterfactual Regret Minimization* — Todd Neller](http://www.cs.cmu.edu/~./guyb/paris/talks/CFR.pdf)
  Walk-through of CFR with Kuhn poker examples. **Use for**: first working CFR implementation.
- [Book: *The Mathematics of Poker* — Chen & Ankenman](https://www.amazon.com/Mathematics-Poker-William-Chen/dp/1886070253)
  Game-theoretic treatment of poker with real examples. **Use for**: connecting game theory concepts to actual poker scenarios.
- [Course: *Algorithmic Game Theory* — Tim Roughgarden (Stanford / YouTube)](https://www.youtube.com/playlist?list=PLEGCF-WLh2RJBqmxvZ0M2SXXQqTlcr2eD)
  **Use for**: mechanism design, auctions, price of anarchy — directly maps to market microstructure questions.

### Probability & Statistics (Quant Interview Foundation)

- [Book: *A Probability Path* — Resnick](https://www.amazon.com/Probability-Path-Birkhauser/dp/0817684081)
  **Use for**: rigorous probability foundations needed for quant interviews — conditioning, martingales, convergence.
- [Book: *Heard on the Street* — Timothy Crack](https://www.amazon.com/Heard-Street-Questions-Quantitative-Interviews/dp/0997318217)
  **Use for**: quant interview practice — probability brainteasers, expected value problems.
- [Book: *A Primer for the Mathematics of Financial Engineering* — Dan Stefanica](https://www.amazon.com/Primer-Mathematics-Financial-Engineering-Second/dp/0979757625)
  **Use for**: the math refresher (linear algebra, calculus, probability) that quant screens test.

### Financial Markets (Context Layer)

- [Book: *Flash Boys* — Michael Lewis](https://www.amazon.com/Flash-Boys-Wall-Street-Revolt/dp/0393351592)
  **Use for**: understanding market microstructure, HFT, and the real-world context of what these firms do.
- [Book: *The Concepts and Practice of Mathematical Finance* — Mark Joshi](https://www.amazon.com/Concepts-Practice-Mathematical-Finance-Mathematics/dp/0521514088)
  **Use for**: serious treatment of how quantitative finance actually works — the bridge between math and trading.
- [Blog: *Quantitative Economics* — Sargent & Stachurski (lectures.quantecon.org)](https://lectures.quantecon.org/)
  **Use for**: RL in economics contexts — dynamic programming, optimal stopping, search models.

### Tools (Force Multipliers Mentioned in JD)

- [Claude Code docs](https://docs.anthropic.com/en/docs/claude-code/overview)
  **Use for**: agentic coding — using AI to ship experiments faster.
- [Weights & Biases docs](https://docs.wandb.ai/)
  **Use for**: experiment tracking — essential for ML research velocity.
- [PyTorch docs](https://pytorch.org/docs/stable/index.html)
  **Use for**: implementing everything above.

## Wisdom (Communities)

- [r/algotrading](https://reddit.com/r/algotrading)
  Mixed signal — some serious practitioners, some noise. **Use for**: high-level discussion, but verify everything.
- [r/reinforcementlearning](https://reddit.com/r/reinforcementlearning)
  **Use for**: RL paper discussion and implementation questions.
- [Quantitative Finance Stack Exchange](https://quant.stackexchange.com/)
  **Use for**: specific quant finance technical questions.
- [AI Alignment Forum / LessWrong](https://www.lesswrong.com/)
  **Use for**: deep reasoning about decision theory — surprisingly relevant to the game-theoretic mindset.
- [PokerAI subreddit / TwoPlusTwo forums](https://www.twoplustwo.com/)
  **Use for**: poker AI discussions (CFR implementations, abstraction techniques).

## Gaps

- No curated resource yet on the specific "rapid research velocity" workflow — how to set up experiment infrastructure (hyperparameter sweeps, backtesting frameworks, data pipelines). May need to synthesize this from multiple sources.
- No resource yet connecting RL exploration to market making specifically. Will need original synthesis.
