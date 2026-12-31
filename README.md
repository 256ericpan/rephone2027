<div align="center">

# 📱 rePhone 2027

**Interspecies Communicator**

**Redefine the next phone with your agent, for every species, to everywhere.**

<img src="./assets/body-2027.jpg" alt="rePhone 2027 concept reference — transparent shell, lime-yellow keys, screen + keyboard, swappable rear module" width="900">

[![Project progress](https://img.shields.io/badge/2027-Project%20progress-226052.svg)](#roadmap)
[![Platform: RK3576 · 6 TOPS NPU](https://img.shields.io/badge/Platform-RK3576%20%C2%B7%206%20TOPS%20NPU-205791.svg)](#specs)
[![OS: Linux + DSH Runtime](https://img.shields.io/badge/OS-Linux%20%2B%20DSH%20Runtime-0E7490.svg)](#specs)
[![Keyboard · 54 keys](https://img.shields.io/badge/Keyboard-54%20keys-6B4A9C.svg)](#specs)
[![Backpack · 8 concepts](https://img.shields.io/badge/Backpack-8%20concepts-A14C23.svg)](#backpacks)

<!-- COMMUNITY:BEGIN -->
[Blog](https://www.seeedstudio.com/blog/tag/rephone/) · [Discord](https://discord.com/channels/862602258452578314/1587641169964302366) · [GitHub](https://github.com/256ericpan/rephone2027) · **[Apply for Early Access](https://rephone-interspecies.seeedstudio-2069.chatgpt.site/?apply=1&utm_source=github#apply)**
<!-- COMMUNITY:END -->

[Project page](https://256ericpan.github.io/rephone2027/) · [English](README.md) · [简体中文](README_zh.md)

</div>

---

<!-- STATUS:BEGIN -->
> **[Project progress](#roadmap) · Hardware design**　31 Dec 2026
> The RK3576’s on-chip PMU manages low-power states. Next up is a 3D-printed fit check for the keyboard and both USB-C ports.
<!-- STATUS:END -->

## 📑 Contents

- [📖 Introduction](#intro)
- [🧭 The Four Pillars](#pillars)
- [🗺️ Project progress](#roadmap)
- [⚙️ Specifications](#specs)
- [🎒 Swappable Backpack](#backpacks)
- [🌟 Community Showcase](#community)
- [📝 Early Access](#early-access)
- [🧱 What Is Open Today](#open)
- [❓ FAQ](#faq)
- [📄 License](#license)
- [🙌 Acknowledgments](#credits)
- [☎ Contact](#contact)

---

<a id="intro"></a>

## 📖 Introduction

**rePhone 2027** is a pocket Linux terminal for agents that stay on the job. It brings an **agent relay**, a **private workspace** and a **field recorder** into one handheld.

**You take your phone. rePhone stays in the field.**

At dusk, Zhiwei points the camera at a white sheet under a lamp. By morning, she wants to see the moment a moon moth landed, how long it stayed and when it flew away. With a different backpack, the same handheld can go back to Johnny’s bench to match a robot arm’s movements to footage of the parts tray.

<a id="pillars"></a>

## 🧭 The Four Pillars

| Pillar | Design goal | Join in |
| :--- | :--- | :--- |
| 🔓 **Open Source Roadmap** | Release apps, adapters, system software and mechanical designs in stages | [Follow the releases](#open) |
| ⌨️ **Pocket Linux** | Type commands on 54 physical keys and dock at a display | [See the handheld concept](assets/hand-2027.jpg) |
| 🎒 **Swappable Backpacks** | Fit a dedicated lens, microphone array or field interface | [Compare eight designs](#backpacks) |
| 🤖 **Agent Native** | Assign a task from the keyboard and review the original images, audio or device records | [Plan a seven-day experiment](https://256ericpan.github.io/rephone2027/#application) |

<a id="roadmap"></a>

## 🗺️ Project progress

<!-- PROGRESS:BEGIN -->
| Year | Date | Milestone |
| --- | --- | --- |
| 2026 | Aug 19 | Product planning began |
|  | Nov 22 | Research began |
| 2027 targets | Jan 4 | Engineering kickoff |
|  | **After CES** | **Reveal & Early Access** |
|  | Mar 5 | 200-unit EVT |
|  | Apr 12 | Design validation (DVT) |
|  | Jun 7 | Pilot run complete |
|  | **Jun 16** | **Mass production starts · First-batch preorders open** |
|  | Jul 1 | First batch complete |

**Early Access** · Apply by Jan 31 at 23:59 (UTC+8). We aim to ship prototypes in Q1 after validation.
<!-- PROGRESS:END -->

<a id="specs"></a>

## ⚙️ Specifications

| R4 design target | Configuration |
| --- | --- |
| Compute | RK3576 · 4 × Cortex-A72 up to 2.2 GHz + 4 × Cortex-A53 up to 2.0 GHz · Mali-G52 MC3 · up to 6 TOPS INT8 · On-chip PMU for low-power states |
| Memory | 8 GB LPDDR5 + 64 GB eMMC · 4 + 32 GB option · combined microSD/SIM tray |
| Interface | 4.0″ AMOLED · 1080 × 1240 · 800 nits · 54-key keyboard with an optional Omarchy-style keymap planned, Agent key, power key, configurable switch and side touch strip |
| Capture | 2 × IMX219 · 8 MP, 1080p30 per camera · 2 mics · 1 W speaker |
| Connectivity | Wi-Fi 6 · Bluetooth 5.4 · NFC · one M.2 Key B and one Key M |
| USB-C 1 | USB 3.2 Gen 1, 5 Gbps · DP 1.4 Alt Mode · PD · OTG / host / device |
| USB-C 2 | USB 2.0, 480 Mbps · PD · data and debugging |
| System | Linux + DSH Runtime · 3000 mAh battery |

[Handheld concept](assets/hand-2027.jpg) · Camera sync, simultaneous USB roles and battery life remain unverified.

<a id="backpacks"></a>

## 🎒 Swappable Backpack

<!-- VOTE:BEGIN -->
[Vote for the backpack you wanted!](https://rephone-interspecies.seeedstudio-2069.chatgpt.site/?vote=1&utm_source=github#vote) · Suggest a new idea on the password-protected project page.
<!-- VOTE:END -->

A detachable **L-shaped cover** wraps from the back to the top. A lens needs a clear view. An array needs an acoustic path. An antenna needs space. Each backpack will have electronics and an enclosure designed for its job.

![Rear and side views of eight backpack concepts at a common scale](assets/backpacks.svg)

*Concept dimensions for comparison. The handheld has two ordinary microphones, both away from the rear panel. Only the optional ARRAY adds four microphones.*

| Direction | Backpack | Field task |
| :--- | :--- | :--- |
| **Vision** | [WATCH](hardware/README.md#watch) · [THERMAL](hardware/README.md#thermal) | Review a moth visit or compare heat maps |
| **Audio** | [ARRAY](hardware/README.md#array) | Locate a sound on the workbench |
| **Radio** | [MESH](hardware/README.md#mesh) | See when a teammate last checked in |
| **Field I/O** | [CLIMATE](hardware/README.md#climate) · [STATION](hardware/README.md#station) · [TRACE](hardware/README.md#trace) | Measure a microclimate, read a weather station or align machine logs |
| **Compute** | [COMPUTE](hardware/README.md#compute) | Count parts near the camera and compare inference costs |

<a id="community"></a>

## 🌟 Community Showcase

**Build 00 · Where did Johnny’s third screw go?**　*Team experiment proposal*

Three picks. Two screws in the tray. Align the arm’s position signal with video of the drop. Find the instant the gripper opens, then give a teammate the same evidence. Can they tell where the screw went?

[Share your build](https://github.com/256ericpan/rephone2027/issues/new?template=backpack.md) with the setup, what happened and a second observer’s findings. Failed experiments are welcome.

<a id="early-access"></a>

## 📝 Early Access

Applications open **after CES 2027** and close **January 31 at 23:59 (UTC+8)**. The [experiment card](https://256ericpan.github.io/rephone2027/#application) saves a local draft only. The application form requires the preview password.

<details>
<summary>Selection, hardware and first-week milestones</summary>

Applications are free. Two reviewers score the problem and alternatives (30), need for hardware (25), seven-day test (25) and replication materials (20). Scores of 70 or more enter discussion. Ties favor new use cases or interfaces.

Selected builders would buy and keep the prototype at a price to be announced and receive an additional production unit once released, subject to final terms. We aim to ship prototypes in Q1 2027 after validation. The plan includes a day-two check-in, a reproducible result by day seven and a write-up by day 21.

</details>

<a id="open"></a>

## 🧱 What Is Open Today

Explore the [web page source](index.html), [backpack design notes](hardware/README.md) and [dimension study](hardware/dimensions.csv). Device adapters, system images and mechanical sources are planned in stages.

<a id="faq"></a>

## ❓ FAQ

<details>
<summary><b>Does it translate animal language?</b></summary>
<p>The first goal is a field record you can replay and verify. Animal translation remains an open research question.</p>
</details>

<details>
<summary><b>Can I plug in a retail board?</b></summary>
<p>The backpacks will use custom modules. M.2 pinouts, buses and power delivery still need validation.</p>
</details>

<details>
<summary><b>Can I contribute without hardware?</b></summary>
<p>Describe a field task, the evidence you would want and an experiment someone else could reproduce in a week.</p>
</details>

<a id="license"></a>

## 📄 License

No project-wide license has been selected. Hardware, software, documentation, data and media will carry their own terms.

<a id="credits"></a>

## 🙌 Acknowledgments

[Seeed Studio](https://www.seeedstudio.com/) · [btop](https://github.com/aristocratos/btop) · [reBot-DevArm](https://github.com/Seeed-Projects/reBot-DevArm)

<a id="contact"></a>

## ☎ Contact

[Questions and builds](https://github.com/256ericpan/rephone2027/issues) · [Draft an experiment](https://256ericpan.github.io/rephone2027/#application)

---

<div align="center">
<sub>rePhone 2027 · Interspecies Communicator</sub>
</div>
