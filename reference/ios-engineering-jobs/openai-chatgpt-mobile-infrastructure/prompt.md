# Anki Zero-to-Hero — OpenAI iOS Engineer, ChatGPT Mobile Infrastructure

## Instructions for the LLM

Generate a complete, self-contained Python script that builds an Anki deck for the
**OpenAI iOS Engineer (ChatGPT Mobile Infrastructure)** role. Output ONLY the Python
script — no explanations, no markdown fences.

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
- **Tags:** `openai-ios`, `chatgpt-infra`, `L0`/`L1`/etc

## Subdeck structure

```
OpenAI iOS Engineer
  :: Zero2Hero :: 01-Swift-Foundations
  :: Zero2Hero :: 02-Platform-Architecture
  :: Zero2Hero :: 03-Performance
  :: Zero2Hero :: 04-Reliability
  :: Zero2Hero :: 05-CI-and-Build
  :: Zero2Hero :: 06-AI-Developer-Productivity
  :: Zero2Hero :: 07-Communication-and-Leadership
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

### 01-Swift-Foundations (30+ cards)
- Swift concurrency: actors, async/await, task groups, unstructured tasks
- Sendable, @Sendable, @MainActor, global actors
- SwiftUI vs UIKit interop, bridging, lifecycle
- Networking layer design: URLSession, async sequences, WebSocket
- Xcode ecosystem: build settings, schemes, xcconfig files
- Swift Package Manager: packages, targets, dependencies, resources
- Modern Swift features: macros, observation, non-copyable types
- App architecture patterns: MVVM, TCA, coordinator pattern

### 02-Platform-Architecture (35+ cards)
- Building foundational frameworks: goals, design principles
- Caching strategies: in-memory, disk, tiered, invalidation
- State management at scale: unidirectional data flow, stores
- Observability framework: logging, metrics, distributed tracing
- Navigation architecture: deeplinks, routing, state restoration
- Component systems: design tokens, theming, reusable components
- Dependency injection: container vs environment vs factory
- Module boundaries and API surface design
- Cross-app framework sharing (ChatGPT, Atlas, Sora)

### 03-Performance (30+ cards)
- App startup: pre-main, dyld, static initializers, optimization
- UI responsiveness: frame drops, main thread blocking
- Memory management: reference cycles, large object tracking, OOMs
- Battery impact: background activity, network, CPU usage
- Profiling tools: Instruments (Time Profiler, Allocations, Leaks)
- os_signpost: custom instrumentation, metric collection
- Performance regression detection: CI benchmarking, threshold alerts
- Architecture patterns for performance: async rendering, diffing
- Image and asset optimization: caching, downsampling, format choice

### 04-Reliability (25+ cards)
- Crash analysis: symbolication, grouping, trend monitoring
- Error handling patterns: Result, throws, recovery, retry
- Crash reporting infrastructure: custom vs third-party
- Release process: phased rollouts, feature flags, kill switches
- Regression prevention: snapshot testing, UI testing, integration tests
- Stability metrics: crash-free rate, ANR rate, OOM rate
- Defensive programming: preconditions, assertions, guard patterns

### 05-CI-and-Build (30+ cards)
- Bazel: BUILD files, rules, targets, workspaces
- Remote caching and execution: build artifacts, action cache
- Incremental builds: dependency graph, affected target detection
- CI pipeline design: stages, parallelization, artifact management
- Test infrastructure: test sharding, flaky test detection, retries
- Code quality guardrails: linting, type checking, static analysis
- Codex agent integration: automated code review, fix suggestions
- Build time optimization: modular targets, precompiled modules

### 06-AI-Developer-Productivity (30+ cards)
- Codex agent design: tool definition, skill composition, context window
- Agent skill systems: DSL design, sandboxing, evaluation
- Prompt patterns for code generation: chain-of-thought, few-shot
- AI code review: diff analysis, suggestion ranking, false positive mgmt
- Automated refactoring: AST-based, regex-based, LLM-guided
- Developer velocity metrics: time-to-merge, PR cycle time
- Guardrails for AI-generated code: safety, correctness, style checks
- Feedback loops: human-in-the-loop, preference learning

### 07-Communication-and-Leadership (20+ cards)
- Cross-team execution: RFC process, design reviews, alignment
- Risk identification: technical debt, dependency risk, schedule risk
- Stakeholder communication: status updates, trade-off presentations
- Incident management: severity levels, on-call, postmortems
- Mentorship: code review as teaching, pair programming
- Engineering strategy: roadmap planning, OKR setting
- Decision frameworks: Amazon writing, shape-up, lightweight ADRs

## Role context

**Company:** OpenAI
**Team:** ChatGPT Mobile Infrastructure
**Level:** Staff+
**Compensation:** $185K – $385K + equity
**Locations:** San Francisco, New York City, Seattle
**Focus areas:** Swift platform, architecture, performance, build/CI, AI developer productivity, reliability, internal tooling and automation

## Script requirements

- Use `genanki`
- Random model ID and deck ID per run
- Output file: `OpenAI_iOS_Engineer_Z2H.apkg`
- File saved to the current directory
