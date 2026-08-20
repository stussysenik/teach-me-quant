# EquiLibre Prep — Glossary

Core terms used across the curriculum. These come with opinionated definitions — when multiple words exist for the same concept, we pick one and stick to it.

## Probability & Expectation

**Expected Value (EV)**:
The probability-weighted average of all possible outcomes of a decision.
_Avoid_: Average outcome, mean payoff

**Conditional Expectation**:
The expected value of a random variable given that some event has occurred or some information is known. \(\mathbb{E}[X \mid Y = y]\).
_Avoid_: Conditional average

**Law of Total Expectation**:
\(\mathbb{E}[X] = \mathbb{E}[\mathbb{E}[X \mid Y]]\). The unconditional expectation equals the expectation of the conditional expectations.
_Avoid_: Tower property, law of iterated expectations (these are real names but "law of total expectation" is clearer)

**Regret (Decision-Theoretic)**:
The difference between the payoff you received and the payoff you would have received had you made a different decision.

**Counterfactual Regret**:
Regret computed by asking "what would my EV have been at this decision point if I'd taken action \(a\), given everything else stayed the same?"

## Game Theory

**Nash Equilibrium**:
A strategy profile where every player's strategy is a best response to everyone else's. No player can increase their EV by unilaterally changing.

**Best Response**:
The strategy (or action) that maximizes a player's EV given the strategies of all other players.

**Zero-Sum Game**:
A game where one player's gain is exactly another player's loss. Poker (chip-based) and most trading games are zero-sum.
_Avoid_: Constant-sum (different concept)

**Imperfect Information**:
A game where players do not have full knowledge of previous moves or the current state. Poker (hidden cards) and markets (hidden order flow) are imperfect information games.
_Avoid_: Incomplete information (technically different — incomplete means you don't know the game itself)

## Reinforcement Learning

**Value Function \(V(s)\)**:
The expected return (sum of future discounted rewards) starting from state \(s\) and following policy \(\pi\).

**Action-Value Function \(Q(s,a)\)**:
The expected return starting from state \(s\), taking action \(a\), and following policy \(\pi\) thereafter.

**Advantage Function \(A(s,a)\)**:
\(Q(s,a) - V(s)\). The regret of taking action \(a\) vs. the average action. Positive advantage = better than average.

**Policy \(\pi(a \mid s)\)**:
A mapping from states to probabilities over actions. The strategy.

**Bellman Equation**:
The recursive relationship that defines value functions: \(V(s) = \mathbb{E}[R + \gamma V(s')]\). The value of a state equals the immediate reward plus the discounted value of the next state. The foundation of all RL.

**Policy Gradient**:
A class of algorithms that update policy parameters in the direction that increases expected return, typically using the gradient of \(\log \pi(a \mid s)\) times the advantage.

**Exploration vs. Exploitation**:
The fundamental tradeoff: do you take the action you believe is best (exploit), or try something uncertain that might be better (explore)?

## Quant Finance (Context Layer)

**Sharpe Ratio**:
Expected excess return per unit of risk (standard deviation of returns). The canonical risk-adjusted performance metric.

**Backtest**:
A simulation of a trading strategy on historical data to estimate how it would have performed.

**Market Microstructure**:
The mechanics of how trading actually happens — order books, spreads, liquidity, execution.

**Capacity**:
The amount of capital a strategy can absorb before its returns degrade (because your own trading moves the market).
