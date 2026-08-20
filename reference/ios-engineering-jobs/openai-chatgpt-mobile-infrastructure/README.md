# OpenAI — iOS Engineer, ChatGPT Mobile Infrastructure

LLM-powered interview prep deck for OpenAI's iOS platform role. One prompt → comprehensive flashcard deck → study for Staff+ iOS engineering interviews at OpenAI.

## Table of Contents

- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Quick Start](#quick-start)
- [Study Index](#study-index)
- [Dependencies](#dependencies)
- [Contributing](#contributing)
- [License](#license)

## How It Works

Three artifacts, one pipeline:

```
                      ┌──────────────────────────────────────┐
                      │             prompt.md                │  Master instruction set.
                      │  Phase 0-5 research, card rules,     │  Feed to any LLM with
                      │  genanki template, verify            │  "OpenAI iOS Engineer"
                      └─────────────────┬────────────────────┘
                                        │ "Make deck on OpenAI iOS Engineer"
                                        ▼
                      ┌──────────────────────────────────────┐
                      │   build_openai_ios_deck.py           │  LLM-generated script.
                      │  genanki deck model, all card calls, │  Covers Swift, infra,
                      │  subdeck structure                   │  perf, CI, AI tooling.
                      └─────────────────┬────────────────────┘
                                        │  python build_openai_ios_deck.py
                                        ▼
                      ┌──────────────────────────────────────┐
                      │  OpenAI_iOS_Engineer_Z2H.apkg        │  Standalone Anki package.
                      │  Anki SQLite DB, hierarchical decks, │  Import via File → Import
                      │  dark theme CSS, mastery tags        │  or double-click.
                      └──────────────────────────────────────┘
```

1. **`prompt.md`** — The master prompt. A 5-phase instruction set that tells the LLM how to research the role, write high-quality cards across 7 mastery levels, and output a runnable Python script. Includes formatting rules, genanki boilerplate, and self-verification checks.

2. **`scripts/*.py`** — The generated Python scripts. Each is self-contained, requires only `genanki`, and produces a single `.apkg` file. Cards follow the Zero-to-Hero methodology: L0 primitives → L6 innovation.

3. **`decks/*.apkg`** — The compiled Anki packages. Import directly into Anki Desktop/AnkiDroid/AnkiWeb. Each deck uses `::` hierarchy for subdeck organization.

### Mastery Levels

| Level | Label      | Focus                                          |
|-------|------------|------------------------------------------------|
| L0    | Primitives | First principles, definitions, the "what"      |
| L1    | Mechanics  | Syntax, tools, daily operations                |
| L2    | Composition| Workflows, patterns, combining primitives      |
| L3    | Design     | Trade-offs, architecture, why things work      |
| L4    | Diagnosis  | Debugging, anti-patterns, common mistakes      |
| L5    | Opinion    | When X over Y, style, best practices           |
| L6    | Innovation | Extending, scripting, internals, new patterns  |

## Project Structure

```
openai-chatgpt-mobile-infrastructure/
├── README.md          ← You are here
├── prompt.md          ← Master LLM prompt (the engine)
├── requirements.txt   ← Python dependency (genanki)
├── scripts/           ← Generated Python deck builders
│   └── build_openai_ios_deck.py
└── decks/             ← Importable Anki packages
    └── OpenAI_iOS_Engineer_Z2H.apkg
```

## Quick Start

### Use existing deck
```bash
# Import directly into Anki
open decks/OpenAI_iOS_Engineer_Z2H.apkg   # macOS
xdg-open decks/OpenAI_iOS_Engineer_Z2H.apkg # Linux
```

### Generate a new deck
```bash
pip install -r requirements.txt

# Feed prompt.md to an LLM with:
# "Create a deck for the OpenAI iOS Engineer role using the instructions in @prompt.md"

# Save the output as scripts/build_openai_ios_deck.py, then:
python scripts/build_openai_ios_deck.py
# → Built 7 decks with 200+ cards -> OpenAI_iOS_Engineer_Z2H.apkg
```

## Study Index

### Subdecks

| Subdeck | Cards | Focus |
|---------|-------|-------|
| 01-Swift-Foundations | ~30 | Concurrency, SwiftUI, UIKit, networking, Xcode ecosystem |
| 02-Platform-Architecture | ~35 | Frameworks, caching, state management, navigation, component systems |
| 03-Performance | ~30 | Startup time, responsiveness, memory, battery, profiling |
| 04-Reliability | ~25 | Crash reduction, error handling, regression prevention, release process |
| 05-CI-and-Build | ~30 | Bazel, CI pipelines, testing guardrails, automation |
| 06-AI-Developer-Productivity | ~30 | Codex agent skills, AI tooling, developer velocity |
| 07-Communication-and-Leadership | ~20 | Cross-team execution, risk identification, stakeholder alignment |

### Key Topics

- **Swift Concurrency**: actors, async/await, Sendable, isolation domains, task groups
- **Performance Engineering**: Instruments, os_signpost, metric dashboards, regression detection
- **Build Systems**: Bazel rules, remote caching, incremental builds, modular targets
- **AI Integration**: Codex agent design, prompt engineering for coding assistants, guardrails
- **Architecture Patterns**: observable state, clean abstractions, enforced contracts, safe defaults

### About the Role

**Team:** ChatGPT Mobile Infrastructure — core Swift platform team serving ChatGPT, Atlas, Sora, and other apps.

**Level:** Staff+ (equivalent to Senior/Staff iOS Engineer)

**Compensation:** $185K – $385K + equity

**Locations:** San Francisco, New York City, Seattle

**Focus areas:** Frameworks, performance, build/CI, AI developer productivity, reliability, internal tooling.

> Card counts are approximate. Run the build script for exact counts after generation.

## Dependencies

### For using existing decks
- [Anki](https://apps.ankiweb.net/) (Desktop) or [AnkiDroid](https://play.google.com/store/apps/details?id=com.ichi2.anki)

### For generating new decks
- **Python 3.8+**
- **[genanki](https://github.com/kerrickstaley/genanki)** — `pip install genanki`

### For generating new decks via LLM
- Any capable LLM (Claude, GPT-4, DeepSeek, Gemini)
- Feed `prompt.md` as context + "OpenAI iOS Engineer" as the instruction

## Contributing

1. Study the deck and identify gaps
2. Edit `prompt.md` to add missing topics
3. Regenerate the build script via LLM
4. Run `python scripts/build_openai_ios_deck.py` to produce the `.apkg`
5. PR with the updated script and deck

### Script conventions
- Filename: `build_openai_ios_deck.py`
- Uses `genanki` with random model/deck IDs
- Cards tagged with L0-L6 mastery levels
- Subdecks via `OpenAI iOS Engineer::Zero2Hero::{NN-Category}` naming
- Dark theme CSS, JetBrains Mono monospace
- Output filename: `OpenAI_iOS_Engineer_Z2H.apkg`

## License

MIT — the prompt, scripts, and decks are free to use, modify, and distribute.
