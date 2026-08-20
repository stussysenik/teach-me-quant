# Ramp — Mobile Engineer, iOS

LLM-powered interview prep deck for Ramp's iOS engineering role. One prompt → comprehensive flashcard deck → study for iOS engineering interviews at Ramp.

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
                      │  genanki template, verify            │  "Ramp iOS Engineer"
                      └─────────────────┬────────────────────┘
                                        │ "Make deck on Ramp iOS Engineer"
                                        ▼
                      ┌──────────────────────────────────────┐
                      │   build_ramp_ios_deck.py             │  LLM-generated script.
                      │  genanki deck model, all card calls, │  Covers SwiftUI, TCA,
                      │  subdeck structure                   │  Bazel, fintech domain.
                      └─────────────────┬────────────────────┘
                                        │  python build_ramp_ios_deck.py
                                        ▼
                      ┌──────────────────────────────────────┐
                      │  Ramp_iOS_Engineer_Z2H.apkg          │  Standalone Anki package.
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
ramp-mobile-engineer-ios/
├── README.md          ← You are here
├── prompt.md          ← Master LLM prompt (the engine)
├── requirements.txt   ← Python dependency (genanki)
├── scripts/           ← Generated Python deck builders
│   └── build_ramp_ios_deck.py
└── decks/             ← Importable Anki packages
    └── Ramp_iOS_Engineer_Z2H.apkg
```

## Quick Start

### Use existing deck
```bash
# Import directly into Anki
open decks/Ramp_iOS_Engineer_Z2H.apkg   # macOS
xdg-open decks/Ramp_iOS_Engineer_Z2H.apkg # Linux
```

### Generate a new deck
```bash
pip install -r requirements.txt

# Feed prompt.md to an LLM with:
# "Create a deck for the Ramp iOS Engineer role using the instructions in @prompt.md"

# Save the output as scripts/build_ramp_ios_deck.py, then:
python scripts/build_ramp_ios_deck.py
# → Built 7 decks with 200+ cards -> Ramp_iOS_Engineer_Z2H.apkg
```

## Study Index

### Subdecks

| Subdeck | Cards | Focus |
|---------|-------|-------|
| 01-Swift-and-SwiftUI | ~30 | Swift concurrency, SwiftUI patterns, state management, compose |
| 02-The-Composable-Architecture | ~35 | Reducers, stores, effects, navigation, dependency injection |
| 03-Fintech-Domain | ~25 | Payments, spend management, accounting automation, financial data |
| 04-Architecture-and-Scale | ~30 | Bazel, modularization, codebase scaling, engineering standards |
| 05-AI-and-Intelligent-Agents | ~25 | AI integration, agent-based features, prompt patterns |
| 06-Product-Engineering | ~20 | Feature launch, cross-functional collaboration, customer feedback |
| 07-Backend-and-Full-Stack | ~20 | React/TypeScript, Python/Flask, SQL, OpenAPI, Buildkite |

### Key Topics

- **The Composable Architecture (TCA)**: reducers, stores, effects, navigation stack, dependency clients
- **SwiftUI + Swift Concurrency**: async/await, @Observable, MVVM vs TCA, performance
- **Fintech Domain Knowledge**: corporate cards, expense management, vendor payments, accounting automation
- **Build and CI**: Bazel, Buildkite, incremental builds, remote caching
- **Full-Stack Awareness**: React/TypeScript, Python/Flask/OpenAPI, SQL
- **Product Engineering**: launching features, code reviews, engineering standards, customer-driven development

### About the Role

**Team:** Mobile Engineering — core iOS team for Ramp's financial operations platform.

**Level:** Mid/Senior (minimum 1 year mobile experience)

**Compensation:** $189K – $330K + equity

**Locations:** New York, NY (HQ); San Francisco, CA; Remote (US/Canada)

**Stack:** Swift, SwiftUI, Swift Concurrency, The Composable Architecture, Bazel, OpenAPI, Buildkite

> Card counts are approximate. Run the build script for exact counts after generation.

## Dependencies

### For using existing decks
- [Anki](https://apps.ankiweb.net/) (Desktop) or [AnkiDroid](https://play.google.com/store/apps/details?id=com.ichi2.anki)

### For generating new decks
- **Python 3.8+**
- **[genanki](https://github.com/kerrickstaley/genanki)** — `pip install genanki`

### For generating new decks via LLM
- Any capable LLM (Claude, GPT-4, DeepSeek, Gemini)
- Feed `prompt.md` as context + "Ramp iOS Engineer" as the instruction

## Contributing

1. Study the deck and identify gaps
2. Edit `prompt.md` to add missing topics
3. Regenerate the build script via LLM
4. Run `python scripts/build_ramp_ios_deck.py` to produce the `.apkg`
5. PR with the updated script and deck

### Script conventions
- Filename: `build_ramp_ios_deck.py`
- Uses `genanki` with random model/deck IDs
- Cards tagged with L0-L6 mastery levels
- Subdecks via `Ramp iOS Engineer::Zero2Hero::{NN-Category}` naming
- Dark theme CSS, JetBrains Mono monospace
- Output filename: `Ramp_iOS_Engineer_Z2H.apkg`

## License

MIT — the prompt, scripts, and decks are free to use, modify, and distribute.
