<div align="center">

# 📱 rePhone 2027

**Interspecies Communicator — a phone for your Agent**

**redefine the next phone, for every species, to every where.**

<img src="./assets/body-2027.jpg" alt="rePhone 2027 concept reference — transparent shell, lime-yellow keys, screen + keyboard, swappable rear module" width="900">

[![Stage: Concept · Early Access](https://img.shields.io/badge/Stage-Concept%20%C2%B7%20Early%20Access-B08A2E.svg)](#-roadmap--status)
[![Platform: RK3576 · 6 TOPS NPU](https://img.shields.io/badge/Platform-RK3576%20%C2%B7%206%20TOPS%20NPU-205791.svg)](#-specifications)
[![OS: Linux + DSH Runtime](https://img.shields.io/badge/OS-Linux%20%2B%20DSH%20Runtime-0E7490.svg)](#-specifications)
[![Keyboard: 10×5 · Omarchy layout](https://img.shields.io/badge/Keyboard-10%C3%975%20%C2%B7%20Omarchy%20layout-6B4A9C.svg)](#-the-four-pillars)
[![Backpack: 2 × M.2 swappable](https://img.shields.io/badge/Backpack-2%20%C3%97%20M.2%20swappable-A14C23.svg)](#-swappable-backpack)

**First wave: the developer community — Open Source · Omarchy · Swappable Backpack · Agent Native**

🌐 [Landing Page](https://256ericpan.github.io/rephone2027/) · 🧪 [Try a Rule](https://256ericpan.github.io/rephone2027/#simulator) · 📝 [Early Access 实验卡](https://256ericpan.github.io/rephone2027/#application) · 🗺️ [Roadmap](https://256ericpan.github.io/rephone2027/#roadmap) · 💬 [Issues](https://github.com/256ericpan/rephone2027/issues)

[English](README.md) · [简体中文](README_zh.md)

</div>

---

> **Status: concept / in development.** Everything here is a design target or concept reference until it is measured. We say what we can prove today — and mark everything else as *pending*.

## 📑 Contents

- [📖 Introduction](#-introduction)
- [🧭 The Four Pillars](#-the-four-pillars)
- [🧪 Try a Rule](#-try-a-rule)
- [🗺️ Roadmap & Status](#%EF%B8%8F-roadmap--status)
- [⚙️ Specifications](#%EF%B8%8F-specifications)
- [🎒 Swappable Backpack](#-swappable-backpack)
- [🌟 Community Showcase](#-community-showcase)
- [📝 Early Access](#-early-access)
- [🧱 What Is Open Today](#-what-is-open-today)
- [❓ FAQ](#-faq)
- [📄 License](#-license)
- [🙌 Acknowledgments](#-acknowledgments)
- [☎ Contact](#-contact)

---

## 📖 Introduction

**rePhone 2027** is a pocket Linux terminal built for always-on agents — an **Agent relay**, a **privacy vault**, and a **field senses terminal** in one handheld.

You carry your phone. rePhone stays at the workbench, in the field, or wherever the job is — and reaches you when it matters. **When should it interrupt you? You write the rule.**

- ⌨️ **A real keyboard, not a voice remote** — 10 × 5 keys + arrows, Omarchy key layout with an Fn layer.
- 🔓 **Open in layers** — rules & tasks → device adapters → system & apps → shell & extensions. Files, licenses and maintainers per layer, released as they are confirmed.
- 🎒 **Swappable backpack** — one detachable L-shaped cover over **two M.2 positions**; five candidate directions: Vision, Audio, Radio, DIY, Compute.
- 🤖 **Agent Native** — keyboard-driven tasks, local context, and a rule that decides when your Agent calls, digests, logs, or waits for missing data.

## 🧭 The Four Pillars

| Pillar | What it means | What you can do today | What we do **not** claim yet |
| :--- | :--- | :--- | :--- |
| **Open Source** | Four folders you can open: rules & tasks / device adapters / system & apps / shell & extensions | Run the rule demo in your browser; follow the repo for releases | ❌ "Already open source" — files and per-component licenses are being confirmed |
| **Omarchy** | Omarchy key layout (Super/Ctrl/Alt/Shift + arrows + Fn layer); Activity Monitor = btop (Tokyo Night) | Try the layout in the simulator; vote for the key you'd keep | ❌ "Officially supports Omarchy"; btop is a demo screenshot, not performance evidence |
| **Swappable Backpack** | One L-shaped cover, two M.2 positions, five candidate directions | Vote how you'd split the two slots | ❌ "Interchangeable / certified" — no pinout, no compatibility list; slot name ≠ interchangeable |
| **Agent Native** | Keyboard dispatches work; a rule decides when it reaches you: CALL / DIGEST / LOG / UNKNOWN | Change a rule; export it; ask a friend to replay it | ❌ Real phone calls or always-on device — the demo is offline simulation |

## 🧪 Try a Rule

**Before you apply: change one rule.** The landing page has a browser version of `call-me-when`:

👉 **[https://256ericpan.github.io/rephone2027/#simulator](https://256ericpan.github.io/rephone2027/#simulator)**

Pick a scenario — board test, robot sorting, or dawn field notes — then change `count`, `threshold`, `quiet` and `missing`:

| Condition (evaluated top to bottom, first match wins) | Result |
| :--- | :--- |
| `missing` → | **UNKNOWN** — no evidence, no conclusion |
| `count < threshold` → | **LOG** — record it, don't notify |
| `quiet` → | **DIGEST** — defer to a summary |
| otherwise → | **CALL** — simulated call |

Six golden cases: `1/1` → CALL · `0/1` → LOG · `3/3 + quiet` → DIGEST · `1/2 + quiet` → LOG · `3/1 + missing` → UNKNOWN · `0/3 + quiet + missing` → UNKNOWN.

*Offline simulation: no real calls, no uploads, no hardware control.*

## 🗺️ Roadmap & Status

We keep **what you can get now** separate from **what is still a plan** — the same way reBot Arm's roadmap does.

| Stage | Status | Evidence / next milestone |
| :--- | :---: | :--- |
| Rule preview `call-me-when` | ✅ Available | [Try a rule](https://256ericpan.github.io/rephone2027/#simulator) — CALL / DIGEST / LOG / UNKNOWN, six golden cases |
| Industrial design review (ID / keymap / backpack) | 🔄 In progress | 2027 ID reference 135 × 80 × 16.5 mm; two M.2 positions; five candidate backpack directions; keymap not final |
| Announcement · Early Access opens | 📅 Planned 2027-01-01 | Application page & terms to be confirmed before circulation |
| Application deadline | 📅 2027-01-31 23:59 UTC+8 | Closes 2027-02-01 00:00 UTC+8 |
| Early Access shipments | 🎯 Target 2027 Q1 | Subject to selection and build readiness |
| Engineering releases (hardware sources, pinout, firmware, SDK, BOM) | ⏳ Pending | Released in layers as per-component permissions are confirmed |

**Legend:** ✅ available now · 🔄 in progress · 📅 scheduled, not yet happened · ⏳ not yet determined.

## ⚙️ Specifications

| Parameter | Value | Status |
| :--- | :--- | :--- |
| Body | 135 × 80 × 16.5 mm | 2027 ID reference · concept |
| SoC | RK3576 · 8nm · 4× Cortex-A72 + 4× Cortex-A53 · Mali-G52 | PRD |
| NPU | 6 TOPS (INT8 · perception-oriented; not a transformer accelerator) | Design target |
| OS | Linux + DSH Runtime (Node.js + Cordis) | PRD |
| Keyboard | 10 columns × 5 rows + arrow keys · Omarchy layout + Fn layer | Design direction · not final |
| Display | ~4.0″ touch · candidate 1080 × 1240 AMOLED (on-cell) | Under selection |
| Wireless | Wi-Fi 6 + BT 5.2 · NFC | PRD |
| Expansion | 1× mPCIe (30 × 51) + 2× M.2 full-size under a detachable L-shaped cover | Structural position · to be re-checked |
| Cameras | Passive stereo · 2× 8 MP (candidates IMX219 / IMX415) · no ToF | Decided 2026-12-16 |
| Audio | 4-mic array (rear square layout, 40–60 mm pitch) · XMOS3800 proposal | In design |
| Battery | Target ≥ 5000 mAh; current structure 3500 mAh | TBD |
| Cooling | Fanless passive · grip area ≤ 45 °C target · no throttling at 25 °C | To be measured |
| I/O | USB-C ×2 (top full-function + side charge/low-speed) · HDMI · 3× SMA antenna positions (optional) | PRD |
| Status | Concept / in development — all figures are design targets pending measurement | — |

*2027 ID reference images: `assets/body-2027.jpg`, `assets/hand-2027.jpg` — concept illustrations, not production drawings.*

## 🎒 Swappable Backpack

One detachable **L-shaped cover** bridges the rear and top. Under the shared cover there are **two M.2 positions**. The two cameras, microphone paths and side controls need clearance; connector keying, bus allocation, power budget and production screw specs are pending. **Do not infer interchangeability from a slot name.**

| Direction | A useful validation result | What still needs checking |
| :--- | :--- | :--- |
| **Vision** · moth at the lamp | Pair one timestamp and frame; keep blank frames as missing | Optical alignment and clear view |
| **Audio** · rooftop beehive | Compare similar weather before flagging a change | Microphone path and vibration |
| **Radio** · snow-coach radio | Show last-seen time; distinguish missing from zero | Mounts, regional options, power |
| **DIY** · repair bench | Show one recorded CAN or RS485 status sample | Adapter interface, enclosure, attribution |
| **Compute** · on-device inference | Replay the same sample with measured timing | Heat, current and supported bus |

LoRa and cellular are planned options. No module is certified by this snapshot. Propose a backpack via an Issue with: version, two-slot occupancy, dimensions, tallest component, cable bend, antenna position, power source, temperature rise, assembly clearance — and list what is **untested**.

## 🌟 Community Showcase

**Build 00 — When should Johnny call?** · *Team example · Simulation*

Three picks, one missed the tray. Threshold 2 → LOG. Lower it to 1 → simulated CALL. Toggle quiet → DIGEST. Mark the record missing → UNKNOWN. Change one number, hand the JSON to someone else to replay — that is a complete first contribution.

No independent field builds are listed yet. **The first one could be yours.**

How to add a build:

1. **Run it** — open [Try a rule](https://256ericpan.github.io/rephone2027/#simulator), choose *robot sorting*, change threshold from 2 to 1.
2. **Get it replayed** — ask someone who hasn't seen the demo to follow your notes; record the first blocker.
3. **Submit a card** — author & reviewer, version, input, expected vs actual, a negative case, redistribution permission. Open an Issue in this repo. Failed runs are welcome; they can carry your name too.

*Simulation and real-hardware results are listed separately. One project counted once, however many times it is retitled.*

## 📝 Early Access

- **Apply** 2027-01-01 → **2027-01-31 23:59 UTC+8** via the [实验卡 on the landing page](https://256ericpan.github.io/rephone2027/#application). Applying costs nothing and does not guarantee a seat.
- **Review** — two reviewers score independently (100): real pain & alternatives 30 · must-have-hardware 25 · 7-day reproducible experiment 25 · independent-review material 20. **≥ 70 enters discussion**; ties prefer uncovered scenarios/interfaces.
- **Selected applicants** buy an Early Access unit at a price still pending approval; after the official release they receive one more production unit. The sample is theirs to keep.
- **Ship** — target Q1 2027, subject to readiness. Then: **D2** first-boot check-in → **D7** first reproducible experiment → **D21** a build (failures welcome).
- While waiting: 5 *Build While Waiting* cards — replay & review · keymap card · backpack proposal card · your "when to call me" rule · claim a task.

> The form on the landing page is a static demo: it stores your card in your browser only (localStorage) and uploads nothing. The official application entry will be announced before 2027-01-01.

## 🧱 What Is Open Today

| Layer | What it will contain | Status |
| :--- | :--- | :---: |
| Rules & tasks | `call-me-when` offline demo, 3 recipes, FORMAT cases, TASKS 01–08 | Being prepared |
| Device adapters | event field tables, recorded samples, integration notes | Planned |
| System & apps | build notes, dependency/version matrix, install/rollback | Planned |
| Shell & extensions | editable structure sources, interface drawings, versioned BOM | Pending design freeze |

**No project-wide license has been selected yet.** Hardware, software, data, documentation and media will each carry an explicit license when released. Until a file is actually published here with a license, please treat this repository as a public work-in-progress — not as open-source code you may redistribute.

## ❓ FAQ

<details>
<summary><b>Is rePhone a phone?</b></summary>
<p>Not a conventional one. It is a pocket Linux terminal for your Agent — "the next phone" redefined: Wi-Fi 6 + BT 5.2 built in; add a cellular or LoRa card via the backpack.</p>
</details>

<details>
<summary><b>Can I buy one? When does it ship?</b></summary>
<p>Not yet. Early Access applications open 2027-01-01 and close 2027-01-31 23:59 UTC+8. Selected applicants pay for an Early Access unit (price pending); official-release buyers get another unit. Target shipment Q1 2027.</p>
</details>

<details>
<summary><b>What is Omarchy, and why the keymap?</b></summary>
<p>Omarchy is an Arch Linux + Hyprland desktop distribution for developers. rePhone borrows its keymap habits (Super/Ctrl/Alt/Shift + arrows + Fn layer) and terminal feel (btop, Tokyo Night). The keymap is still a design direction.</p>
</details>

<details>
<summary><b>What is the swappable backpack?</b></summary>
<p>A detachable L-shaped cover over two M.2 positions. Five candidate directions: Vision, Audio, Radio, DIY, Compute. No pinout, certification or compatibility list exists yet — slot name ≠ interchangeable.</p>
</details>

<details>
<summary><b>Is the "simulated call" a real phone call?</b></summary>
<p>No. CALL / DIGEST / LOG / UNKNOWN are outcomes of an offline rule simulator. It makes no calls, uploads nothing and controls no hardware.</p>
</details>

<details>
<summary><b>Can I take part without hardware?</b></summary>
<p>Yes — change a rule, replay someone else's, vote on a key, propose a backpack, fix a doc. Your first contribution can happen in week one.</p>
</details>

<details>
<summary><b>Does "Interspecies Communicator" mean animal translation?</b></summary>
<p>No. It is a long-term vision: start by making birdsong and other field signals into recordings you can replay and verify. Cross-species understanding is future exploration — not a claimed translation capability.</p>
</details>

<details>
<summary><b>What happens to my form data?</b></summary>
<p>On this static page the card stays in your browser (localStorage) and is never uploaded. The official application entry will state its data handling when it opens.</p>
</details>

## 📄 License

**No project-wide license has been selected yet.** See [What Is Open Today](#-what-is-open-today). Per-component licenses (hardware / software / data / documentation / media) will be published as each layer is released. Brand assets and product images require separate review.

## 🙌 Acknowledgments

- [Seeed Studio](https://www.seeedstudio.com/) — project home and community
- [Omarchy](https://omarchy.org/) — the keymap and terminal-first desktop culture we borrow from
- [btop](https://github.com/aristocratos/btop) — the Activity Monitor look used in concept visuals
- [reBot-DevArm](https://github.com/Seeed-Projects/reBot-DevArm) — inspiration for how an open-source hardware README and roadmap are structured

## ☎ Contact

Open an [Issue](https://github.com/256ericpan/rephone2027/issues) for questions, bug reports, or to submit a build card. For Early Access, use the form on the [landing page](https://256ericpan.github.io/rephone2027/#application).

---

<div align="center">
<sub>rePhone 2027 · Interspecies Communicator · concept / in development · 2026-12-28</sub>
</div>
