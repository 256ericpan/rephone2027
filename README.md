<div align="center">

# rePhone 2027

**Interspecies Communicator · Give your agent its own phone.**

[简体中文](README_zh.md)　·　[Explore backpacks](https://256ericpan.github.io/rephone2027/#backpacks)　·　[Try a rule](https://256ericpan.github.io/rephone2027/#simulator)　·　[Early Access](#early-access)

<a href="https://256ericpan.github.io/rephone2027/"><img src="assets/body-2027.jpg" alt="Front and back concept views of rePhone with a physical keyboard and removable cover" width="900"></a>

<sub>Concept render　 /　 Linux　 /　 RK3576　 /　 54 physical keys　 /　 Removable backpacks</sub>

</div>

Leave rePhone at the workbench. When the arm misses a screw, should your agent log it, save it for later, or call you? **You set the rule.** Swap the backpack to follow a different signal, from a sound cue to a weather reading.

> **Developer preview** · The browser demo and design files are available now. The handheld and its backpack integrations are engineering targets awaiting bench tests.

## Try it in a minute

Open [Johnny’s sorting task](https://256ericpan.github.io/rephone2027/#simulator) or open [index.html](index.html) locally after cloning. One of three screws missed the tray.

| Change one thing at a time | Result |
| --- | --- |
| Start with one miss and a threshold of two | **LOG** records the miss |
| Lower the threshold to one | **CALL** simulates a call |
| Turn on quiet mode | **DIGEST** holds the alert |
| Mark the observation missing | **UNKNOWN** waits for evidence |

Export the rule JSON and have a teammate import it. The demo uses sample events and runs locally. It makes no calls, controls no hardware and runs no sensor models. The interactive page is in Chinese.

## Swappable backpacks

Each design starts with a Seeed Studio part. Follow a **build** for wiring, power, mounting, test criteria and sources, or select a **sample** to try its alert rule.

| Build | Reference hardware | Sample |
| --- | --- | --- |
| [ARRAY](hardware/README.md#array) | reSpeaker XVF3800 · 4 mics, 44 mm pitch | [Locate a sound cue](https://256ericpan.github.io/rephone2027/?pack=ARRAY#backpacks) |
| [CLIMATE](hardware/README.md#climate) | Grove SHT40 · 20 × 40 mm | [Compare humidity windows](https://256ericpan.github.io/rephone2027/?pack=CLIMATE#backpacks) |
| [WATCH](hardware/README.md#watch) | XIAO ESP32S3 Sense · fixed-focus camera | [Review a moth visit](https://256ericpan.github.io/rephone2027/?pack=WATCH#backpacks) |
| [THERMAL](hardware/README.md#thermal) | Grove MLX90640 · 32 × 24, 55° × 35° | [Compare hot spots](https://256ericpan.github.io/rephone2027/?pack=THERMAL#backpacks) |
| [MESH](hardware/README.md#mesh) | Wio-SX1262 + XIAO ESP32S3 · LoRa peer | [Check the last report](https://256ericpan.github.io/rephone2027/?pack=MESH#backpacks) |
| [STATION](hardware/README.md#station) | XIAO RS485 + external SenseCAP ONE S1000 V2 | [Spot a stale reading](https://256ericpan.github.io/rephone2027/?pack=STATION#backpacks) |
| [TRACE](hardware/README.md#trace) | XIAO CAN · MCP2515 + SN65HVD230 | [Review a bench log](https://256ericpan.github.io/rephone2027/?pack=TRACE#backpacks) |
| [COMPUTE](hardware/README.md#compute) | Grove Vision AI V2 + OV5647-62 | [Flag an empty tray](https://256ericpan.github.io/rephone2027/?pack=COMPUTE#backpacks) |

[Parts list with SKUs](hardware/BOM.csv) · [Printable fit gauges](hardware/fit/) · [Submit a field test](https://github.com/256ericpan/rephone2027/issues/new?template=backpack.md)

A0 uses USB or a local network for initial tests. Both M.2 slots stay free. The carrier, pinout and power budget still need validation. The base unit has **two ordinary microphones and none on the back**. The four-mic array belongs to the optional ARRAY backpack.

<details>
<summary><strong>Compare the board outlines before printing</strong></summary>

![Top views of XIAO and Grove SHT40 test gauges and the 44 mm microphone spacing reference](assets/fit.svg)

The hatched areas show the gauges. The 44 mm value describes microphone spacing. Measure the enclosure before designing its clamp.

</details>

## Host specifications

| R4 design target | Configuration |
| --- | --- |
| Compute | RK3576 · 4 × Cortex-A72 up to 2.2 GHz + 4 × Cortex-A53 up to 2.0 GHz · Mali-G52 MC3 · up to 6 TOPS INT8 |
| Memory | 8 GB LPDDR5 + 64 GB eMMC · 4 + 32 GB option · combined microSD/SIM tray |
| Interface | 4.0″ AMOLED · 1080 × 1240 · 800 nits · 54-key keyboard with Omarchy-inspired shortcuts, Agent key, power key, configurable switch and side touch strip |
| Capture | 2 × IMX219 · 8 MP, 1080p30 per camera · 2 mics · 1 W speaker |
| Connectivity | Wi-Fi 6 · Bluetooth 5.4 · NFC · one M.2 Key B and one Key M |
| USB-C 1 | USB 3.2 Gen 1, 5 Gbps · DP 1.4 Alt Mode · PD · OTG / host / device |
| USB-C 2 | USB 2.0, 480 Mbps · PD · data and debugging |
| System | Linux + DSH Runtime · 3000 mAh battery |

[Handheld concept](assets/hand-2027.jpg) · Camera sync, simultaneous USB roles and battery life remain unverified.

## Early Access

Applications are planned for **January 1–31, 2027**, closing at **23:59 UTC+8**. The [experiment card](https://256ericpan.github.io/rephone2027/#application) saves a local draft only. The official application link and terms are pending.

<details>
<summary>Selection, hardware and first-week milestones</summary>

Applications are free. Two reviewers score the problem and alternatives (30), need for hardware (25), seven-day test (25) and replication materials (20). Scores of 70 or more enter discussion. Ties favor new use cases or interfaces.

Selected builders would buy and keep the prototype at a price to be announced and receive an additional production unit once released, subject to final terms. Q1 2027 is the shipping target. The plan includes a day-two check-in, a reproducible result by day seven and a write-up by day 21.

</details>

## Contribute

[Open an issue](https://github.com/256ericpan/rephone2027/issues) with the part revision, inputs, expected result and one failure. Redact private data. For design changes, edit [packs.json](hardware/packs.json), run `python3 tools/sync.py`, then run `node tools/test.mjs`.

Hardware sources, adapters and system images are planned in stages. No project-wide license has been selected. Media and third-party assets have separate terms.

[Seeed Studio](https://www.seeedstudio.com/) · [Omarchy](https://omarchy.org/) · [btop](https://github.com/aristocratos/btop) · [reBot-DevArm](https://github.com/Seeed-Projects/reBot-DevArm)
