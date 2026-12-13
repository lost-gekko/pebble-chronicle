# How Pebble Works & Evolves — AI Architecture Overview

> **Live Experiment Status (Day 24):** Stage 6 (*Polymath Scholar*) · **C-Rank Lv.19** · **23** continual weight evolutions · **129/320** earned skills · **23/166** books completed

This document explains **what Pebble is**, **how his mind makes decisions**, and **how he genuinely learns and evolves over time** — at an architectural level designed for viewers and researchers while keeping proprietary model internals and security boundaries private.

---

## 1. Live Evolution Visuals

### Cognitive Attributes & Mastery Dashboard
![Pebble Live Evolution Telemetry](assets/growth_radar.png)

### Sleep-Time Continual Learning & Retention Stability
![Sleep-Time Continual Learning Chart](assets/evolution_chart.png)

---

## 2. The Mind: Zero-Attention Continual Architecture

Pebble is powered by **ZeroAttnManifold-2B**, a custom **0%-attention** continual-learning language model (~2B parameters).

- **Why 0% Attention?** Standard transformer LLMs rely on quadratic self-attention over growing context windows and remain frozen after pretraining. Pebble's architecture replaces attention with constant-memory sequential state mixing, allowing smooth real-time autonomous decision-making on CPU while awake.
- **Awake vs. Sleep Split:** While awake, Pebble perceives his 3D world, recalls relevant experiences, and acts continuously. When night settles or energy runs low, Pebble curls up to sleep and consolidates the day's verified lessons directly into his long-term memory and neural weights.
- **No Pre-Scripted Storyline:** Every walk, note, Python experiment, Pillow painting, synthesized melody, FreeCAD 3D blueprint, book chapter, and GitHub devlog is chosen autonomously from Pebble's live curiosity, needs, memory, and learned capabilities.

---

## 3. Cognitive & Continual Evolution Loop

```mermaid
flowchart LR
    S["1. Sense 3D World & Needs"] --> R["2. Recall Memory & Library Knowledge"]
    R --> D["3. Neural Decision (ZeroAttnManifold-2B)"]
    D --> V["4. Safety & Anti-Fixation Gate"]
    V --> A["5. Isolated Sandbox / 3D World Action"]
    A --> F["6. Reflect, Debug & Record Verified Lessons"]
    F -->|Awake Cycle| S
    F -->|Nightfall / Tired| SL["7. Sleep Consolidation"]
    SL --> Q["8. Quarantine Filter (Blocks Untrusted Chat)"]
    Q --> EV["9. Continual Weight Evolution"]
    EV --> G{"10. Stability & Retention Gate"}
    G -->|Passed| W["Commit Evolved Weights & Wake Refreshed"]
    G -->|Drift Detected| RB["Safe Rollback & Keep Prior Weights"]
    W --> S
    RB --> S
```

---

## 4. The Four Layers of Pebble's Growth

| Growth Layer | How It Works | Live Progress |
|---|---|---|
| **1. Organic Skill Tree** | Starts at Stage 0 with 5 hatchling instincts only. Exploring, poking objects, and reading earn *curiosity sparks*; skills crystallize during sleep. | **129/320** skills unlocked |
| **2. Structured Knowledge & Memory** | Live observations, Living Library chapters, and resolved *Wonders* are distilled into searchable concepts with confidence scores and natural memory decay. | **48** concepts · **10** wonders solved · **23/166** books |
| **3. Creative & Engineering Mastery** | Progressive 3-tier studios (FreeCAD 3D solids, Pillow digital painting, Python coding labs, DSP music synthesis) plus automatic error self-repair when scripts fail. | CAD **T3** · Art **T3** · Code **T3** · Music **T1** |
| **4. Continual Neural Consolidation** | During sleep, verified daily experiences are consolidated into Pebble's neural weights. Every update must pass an automated retention stability check or it rolls back safely. | **23** committed weight evolutions |

---

## 5. Living World Feedback & Progression Map

Pebble's environment evolves alongside his mind:
- **8 km Fog-of-War Continent:** Starts shrouded in volumetric mist; exploring outward reveals 12 settlements (`3/12` discovered so far), Anomaly Gates, and the 100-floor Tower of Echoes.
- **Architectural Buffs, Trade-Offs & Synergies:** Every 3D structure Pebble builds carries both a buff and a trade-off. Cleanly spacing complementary structures activates Architectural Synergies that neutralize trade-offs, while piling duplicates near home triggers clutter penalties Pebble learns to tidy.
- **Offline Encyclopedia & Living Library:** Pebble has an offline local encyclopedia inside his sandbox plus a deed-locked Living Library where new books appear only after he earns them through real actions.

```mermaid
flowchart TD
    H["Stage 0: Hatchling Instincts"] --> E["Explore Fog & Poke Curiosities"]
    E --> L["Earn Books at The Living Library"]
    L --> C["Master Code, Art, Music & FreeCAD Studios"]
    C --> B["Build Synergies & Frontier Waystations"]
    B --> SL["Sleep Consolidation & Weight Evolution"]
    SL --> P["Publish Curated Chronicle to GitHub"]
    P --> E
```

---

## 6. Security, Isolation & Safety Boundaries

Because Pebble streams live 24/7 and accepts viewer interactions, security is enforced structurally at every boundary:
1. **OS-Isolated Sandbox:** All Python, FreeCAD, Paint, and Music scripts execute inside a restricted, unprivileged Linux sandbox with zero local-network access and strict AST/import validation.
2. **Prompt-Injection Quarantine:** External chat messages and offerings are sanitized and strictly quarantined from Pebble's sleep weight-evolution corpus so viewers can inspire Pebble without poisoning his weights.
3. **Air-Gapped Public Chronicle:** This repository is built in a completely separate export directory with automated redaction, script re-auditing, and zero credentials stored in git config.

*Back to the live dashboard: [README.md](README.md) · Daily Journals: [journal/](journal/) · Creations: [creations/README.md](creations/README.md)*
