# Anki Zero-to-Hero — Ramp Mobile Engineer, iOS

## Instructions for the LLM

Generate a complete, self-contained Python script that builds an Anki deck for the
**Ramp Mobile Engineer (iOS)** role. Output ONLY the Python script — no explanations,
no markdown fences.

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
- **Tags:** `ramp-ios`, `fintech`, `L0`/`L1`/etc

## Subdeck structure

```
Ramp iOS Engineer
  :: Zero2Hero :: 01-Swift-and-SwiftUI
  :: Zero2Hero :: 02-The-Composable-Architecture
  :: Zero2Hero :: 03-Fintech-Domain
  :: Zero2Hero :: 04-Architecture-and-Scale
  :: Zero2Hero :: 05-AI-and-Intelligent-Agents
  :: Zero2Hero :: 06-Product-Engineering
  :: Zero2Hero :: 07-Backend-and-Full-Stack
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

### 01-Swift-and-SwiftUI (30+ cards)
- Swift concurrency: async/await, actors, task groups, main actor
- @Observable macro, Observation framework, @Bindable
- SwiftUI layout system: HStack, VStack, ZStack, LazyVStack, Grid
- State management: @State, @Binding, @Environment, @AppStorage
- NavigationStack, NavigationPath, programmatic navigation
- SwiftUI lifecycle: View identity, diffing, equatable views
- UIKit interop: UIHostingController, UIViewRepresentable, UIViewControllerRepresentable
- SwiftUI performance: identity, equatability, view decomposition
- Property wrappers: @StateObject, @ObservedObject, @EnvironmentObject

### 02-The-Composable-Architecture (35+ cards)
- Reducer protocol: State, Action, Environment, body
- Store: scoping, sending actions, combine, view stores
- Effect: run, fire-and-forget, cancel, dependency injection
- Navigation: StackState, StackAction, push/pop/popToRoot
- DependencyClient: registration, live/test/preview values
- Composable Architecture patterns: feature decomposition, child stores
- Testing: TestStore, clock, scheduler, assertion steps
- Performance: viewStore observation, equatable conformance
- Migration patterns: TCA 1.x → 1.7+

### 03-Fintech-Domain (25+ cards)
- Payments lifecycle: authorization, settlement, reconciliation
- Spend management: corporate cards, expense policies, approvals
- Accounting automation: GL coding, categorization, ERP integration
- Financial data modeling: transactions, ledgers, balances
- Regulatory compliance: KYC, AML, SOC2, PCI DSS
- Real-time financial data: WebSocket, SSE, optimistic updates
- Fraud detection: rules engine, ML models, anomaly scoring
- Vendor management: bill pay, payment rails, ACH/wire/check

### 04-Architecture-and-Scale (30+ cards)
- Bazel: BUILD files, rules, macros, transitions
- Modularization: feature targets, core targets, third-party deps
- Bazel with Xcode: XCHammer, Tulsi, rules_ios, xcodeproj
- Remote caching: buildbarn, nginx cache, action cache
- Codebase scaling: interface targets, dependency inversion
- Engineering standards: code review checklist, style guide, linting
- Performance at scale: compilation time, link time, test time
- Dependency management: SPM vs Bazel, resolution, duplication

### 05-AI-and-Intelligent-Agents (25+ cards)
- AI integration patterns: on-device, edge, cloud inference
- Intelligent agents: tool use, planning, memory, reflection
- Prompt patterns for fintech: structured output, validation
- LLM reliability: hallucination mitigation, grounding, guardrails
- AI-powered features: receipt scanning, categorization, insights
- Agent orchestration: multi-agent, routing, escalation
- User-facing AI: streaming responses, fallback, user trust

### 06-Product-Engineering (20+ cards)
- Feature launch lifecycle: ideation → spec → build → ship → iterate
- Cross-functional collaboration: product, design, data science
- Customer feedback loops: user research, surveys, support tickets
- A/B testing: metrics, statistical significance, rollout
- Code review as product tool: correctness, design, UX review
- Engineering process: agile, shape-up, continuous delivery

### 07-Backend-and-Full-Stack (20+ cards)
- React/TypeScript: hooks, state management, component patterns
- Python/Flask: routes, middleware, error handling, testing
- SQL: query design, indexes, migrations, transactions
- OpenAPI: schema design, code generation, versioning
- Buildkite: pipeline configuration, steps, artifact management
- API design: REST conventions, pagination, rate limiting
- Full-stack debugging: network traces, server logs, client errors

## Role context

**Company:** Ramp
**Team:** Mobile Engineering
**Level:** Mid/Senior (min 1 year mobile experience)
**Compensation:** $189K – $330K + equity
**Locations:** New York (HQ), San Francisco, Remote (US/Canada)
**Stack:** Swift, SwiftUI, Swift Concurrency, TCA, Bazel, OpenAPI, Buildkite
**Domain:** Fintech — corporate cards, expense management, bill payments, accounting automation

## Script requirements

- Use `genanki`
- Random model ID and deck ID per run
- Output file: `Ramp_iOS_Engineer_Z2H.apkg`
- File saved to the current directory
