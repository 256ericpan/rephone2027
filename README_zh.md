<div align="center">

# 📱 rePhone 2027

**Interspecies Communicator · 跨物种通信器 — 给 Agent 一台自己的手机**

**redefine the next phone, for every species, to every where.**
**重新定义手机，为每一个物种，到每一个地方。**

<img src="./assets/body-2027.jpg" alt="rePhone 2027 概念参考：透明磨砂壳、荧光黄绿按键、上屏下全键盘、背面可拆扩展模块" width="900">

[![Stage: Concept · Early Access](https://img.shields.io/badge/Stage-Concept%20%C2%B7%20Early%20Access-B08A2E.svg)](#-路线图与状态)
[![Platform: RK3576 · 6 TOPS NPU](https://img.shields.io/badge/Platform-RK3576%20%C2%B7%206%20TOPS%20NPU-205791.svg)](#-规格)
[![OS: Linux + DSH Runtime](https://img.shields.io/badge/OS-Linux%20%2B%20DSH%20Runtime-0E7490.svg)](#-规格)
[![Keyboard: 10×5 · Omarchy layout](https://img.shields.io/badge/Keyboard-10%C3%975%20%C2%B7%20Omarchy%20layout-6B4A9C.svg)](#-四个关键词)
[![Backpack: 2 × M.2 swappable](https://img.shields.io/badge/Backpack-2%20%C3%97%20M.2%20swappable-A14C23.svg)](#-可替换的背包)

**第一波 · 开发者社区 — 开源 · Omarchy · 可替换的背包 · Agent Native**

🌐 [落地页](https://256ericpan.github.io/rephone2027/) · 🧪 [试一条规则](https://256ericpan.github.io/rephone2027/#simulator) · 📝 [Early Access 实验卡](https://256ericpan.github.io/rephone2027/#application) · 🗺️ [路线图](https://256ericpan.github.io/rephone2027/#roadmap) · 💬 [Issues](https://github.com/256ericpan/rephone2027/issues)

[English](README.md) · [简体中文](README_zh.md)

</div>

---

> **状态：概念稿 / 开发中。** 在实测之前，这里的一切都是设计目标或概念参考。我们只写今天能证明的，其余都标「待定」。

## 📑 目录

- [📖 简介](#-简介)
- [🧭 四个关键词](#-四个关键词)
- [🧪 试一条规则](#-试一条规则)
- [🗺️ 路线图与状态](#-路线图与状态)
- [⚙️ 规格](#-规格)
- [🎒 可替换的背包](#-可替换的背包)
- [🌟 社区作品墙](#-社区作品墙)
- [📝 Early Access](#-early-access)
- [🧱 今天开放了什么](#-今天开放了什么)
- [❓ FAQ](#-faq)
- [📄 许可](#-许可)
- [🙌 致谢](#-致谢)
- [☎ 联系](#-联系)

---

## 📖 简介

**rePhone 2027** 是一台为常驻 Agent 打造的口袋 Linux 终端：**Agent 中转站 ＋ 隐私保险箱 ＋ 现场感官终端**，三件事装进一台手持设备。

你带着手机走；rePhone 留在工作台、留在现场。**它什么时候该找你？规则由你写。**

- ⌨️ **真键盘，不是语音遥控器** — 10 × 5 键 + 方向键，Omarchy 键位 + Fn 层。
- 🔓 **分层开源** — 规则与任务 → 设备适配 → 系统与应用 → 外壳与扩展；每一层都给到真实文件、版本、许可与维护人，确认一批放一批。
- 🎒 **可替换的背包** — 一块可拆 L 形盖，盖下**两个 M.2 位**；五个候选方向：Vision / Audio / Radio / DIY / Compute。
- 🤖 **Agent Native** — 键盘派活、本地上下文，再用一条规则决定它何时 CALL、DIGEST、LOG，或等数据补齐（UNKNOWN）。

## 🧭 四个关键词

| 关键词 | 是什么 | 今天能做什么 | 还**不能**说什么 |
| :--- | :--- | :--- | :--- |
| **开源** | 四个能打开的文件夹：规则与任务 / 设备适配 / 系统与应用 / 外壳与扩展 | 在浏览器里跑规则演示；关注仓库更新 | ❌「已开源」——文件与逐项许可还在确认 |
| **Omarchy** | Omarchy 键位（Super/Ctrl/Alt/Shift + 方向 + Fn 层）；Activity Monitor 跑 btop（Tokyo Night） | 在模拟器里体验；投票「最想留下的一颗键」 | ❌「官方支持 Omarchy」；btop 是演示环境截图，不是性能证据 |
| **可替换的背包** | 一块 L 形盖、两个 M.2 位、五个候选方向 | 投票：两槽怎么分 | ❌「可互换 / 已认证」——无针脚表、无兼容列表；槽名 ≠ 可互换 |
| **Agent Native** | 键盘派活；规则决定何时找你：CALL / DIGEST / LOG / UNKNOWN | 改一条规则，导出 JSON 让朋友复测 | ❌ 真实来电 / 真机常驻——演示是离线模拟 |

## 🧪 试一条规则

**申请之前：先改一条规则。** 落地页里有 `call-me-when` 的网页版：

👉 **[https://256ericpan.github.io/rephone2027/#simulator](https://256ericpan.github.io/rephone2027/#simulator)**

选一个场景——开发板测试、机械臂分拣、晨间观察——改 `count`、`threshold`、`quiet`、`missing`：

| 条件（从上往下，首次满足即返回） | 结果 |
| :--- | :--- |
| `missing` → | **UNKNOWN** — 无证据，不判断 |
| `count < threshold` → | **LOG** — 先记下来，不打扰 |
| `quiet` → | **DIGEST** — 稍后摘要 |
| 否则 → | **CALL** — 模拟来电 |

六组用例：`1/1` → CALL · `0/1` → LOG · `3/3 + quiet` → DIGEST · `1/2 + quiet` → LOG · `3/1 + missing` → UNKNOWN · `0/3 + quiet + missing` → UNKNOWN。

*离线模拟：不发起真实通话、不上传数据、不控制硬件。*

## 🗺️ 路线图与状态

像 reBot Arm 的路线图一样，把**现在能拿到什么**与**还只是计划**分开写。

| 阶段 | 状态 | 证据 / 下一步 |
| :--- | :---: | :--- |
| 规则预览 `call-me-when` | ✅ 可试 | [试一条规则](https://256ericpan.github.io/rephone2027/#simulator) — CALL / DIGEST / LOG / UNKNOWN，六组用例 |
| 工业设计评审（ID / 键位 / 背包） | 🔄 进行中 | 2027 ID 参考 135 × 80 × 16.5 mm；两个 M.2 位；五个候选背包方向；键位未定稿 |
| 公告 · Early Access 开放 | 📅 计划 2027-01-01 | 确认报名页与条款后发出 |
| 申请截止 | 📅 2027-01-31 23:59（UTC+8） | 2 月 1 日 00:00 停收 |
| Early Access 发货 | 🎯 目标 2027 Q1 | 视入选与样机就绪情况 |
| 工程发布（硬件源文件 / 针脚 / 固件 / SDK / BOM） | ⏳ 待定 | 逐项确认许可后分批发布 |

**图例：** ✅ 现在就能拿到 · 🔄 进行中 · 📅 已排期未发生 · ⏳ 尚未确定。

## ⚙️ 规格

| 参数 | 值 | 状态 |
| :--- | :--- | :--- |
| 机身尺寸 | 135 × 80 × 16.5 mm | 2027 ID 参考 · 概念稿 |
| 主控 SoC | RK3576 · 8nm · 4×A72 + 4×A53 · Mali-G52 | PRD |
| NPU | 6 TOPS（INT8 · 面向感知；不是 transformer 加速器） | 设计目标 |
| 系统 | Linux + DSH Runtime（Node.js + Cordis） | PRD |
| 键盘 | 10 列 × 5 行 + 方向键 · Omarchy 键位 + Fn 层 | 设计方向 · 未定稿 |
| 屏幕 | 约 4.0″ 触控 · 主选 1080×1240 AMOLED（on-cell） | 选型中 |
| 无线 | Wi-Fi 6 + BT 5.2 · NFC | PRD |
| 扩展 | 1× mPCIe（30×51）+ 2× M.2 full-size · 可拆 L 形盖 | 结构位置 · 待复核 |
| 摄像头 | 被动双目 · 2× 800 万像素（候选 IMX219 / IMX415）· 无 ToF | 12-16 已定 |
| 音频 | 4 麦阵列（背面正方形 · 40–60mm 间距）· XMOS3800 方案 | 方案中 |
| 电池 | 目标 ≥5000mAh；当前结构方案 3500mAh | 待定 |
| 散热 | 无风扇被动 · 握持区 ≤45℃ 目标 · 25℃ 环境不降频 | 待实测 |
| 接口 | USB-C ×2（顶部全功能 + 侧边充电/低速）· HDMI · 3× SMA 天线位（选配） | PRD |
| 状态 | 概念稿 / 开发中 —— 所有指标为设计目标，尚待实测 | — |

*2027 ID 参考图：`assets/body-2027.jpg`、`assets/hand-2027.jpg` —— 概念参考，非量产图。*

## 🎒 可替换的背包

一块可拆的 **L 形盖**同时覆盖背面与顶部；盖下是**两个 M.2 位**。双摄、麦克风路径与侧键需要净空；连接器防呆、总线分配、功耗预算与量产螺丝规格待定。**不要从槽名推断可互换。**

| 方向 | 一个有用的验证结果 | 还差什么 |
| :--- | :--- | :--- |
| **Vision** · 月蛾访灯 | 一对时间戳与帧；空帧记为缺失 | 光轴对齐、无遮挡视野 |
| **Audio** · 屋顶蜂箱 | 先比较相似天气，再标记变化 | 麦克风路径与振动 |
| **Radio** · 野雪教练 | 显示 last-seen；区分缺失与零 | 安装、区域选项、供电 |
| **DIY** · 维修台 | 一条 CAN / RS485 状态样例 | 转接接口、外壳、署名 |
| **Compute** · 本地推理 | 同一份样例，记录实测时延 | 散热、电流、支持的总线 |

LoRa 与蜂窝是规划选项；本快照没有任何模组通过认证。提案请在 Issue 里附：版本、两槽占用、尺寸、最高元件、线缆弯折、天线位置、功耗来源、温升、拆装净空——以及**未测项**。

## 🌟 社区作品墙

**Build 00 — Johnny 什么时候应该打电话？** · *团队示例 · 模拟*

三次抓取，一次未入盘。阈值 2 → LOG；降到 1 → 模拟 CALL；勾选勿扰 → DIGEST；记录缺失 → UNKNOWN。改一个数、把 JSON 交给另一个人复测，就是一次完整的贡献。

还没有独立的外部作品——**第一个可以是你**。

如何加一张作品卡：

1. **跑一遍** — 打开 [试一条规则](https://256ericpan.github.io/rephone2027/#simulator)，选「机械臂分拣」，把阈值从 2 改成 1。
2. **找个人复测** — 没看过演示的人按说明做一遍，记下第一个卡点。
3. **交作品卡** — 作者与复测者 / 版本 / 输入 / 预期与实际 / 失败反例 / 许可范围；在本仓库开 Issue 提交。失败也欢迎、也可署名。

*模拟与真机分列；同一作品换标题只计一次。*

## 📝 Early Access

- **申请** 2027-01-01 → **2027-01-31 23:59（UTC+8）**，用落地页的[实验卡](https://256ericpan.github.io/rephone2027/#application)。申请不收费，也不保证名额。
- **评审** — 双人独立评分（100 分）：真实痛点与替代 30 · 必须上硬件 25 · 7 天可验证实验 25 · 复测材料 20。**≥70 进入讨论**；同分优先补齐未覆盖的场景 / 接口。
- **入选** — 以待批价格付费购买 Early Access 样机；正式版推出后另赠一台正式机；样机保留。
- **发货** — 目标 2027 Q1（视就绪情况）。之后：**D2** 首启回访 → **D7** 第一份可复现实验 → **D21** 一份作品（失败也欢迎）。
- 等待期：5 张 *Build While Waiting* 任务卡 —— 复测 · 键位卡 · 背包提案卡 · 我的「什么时候找我」规则 · 认领一题。

> 落地页的实验卡是静态演示：只把内容存在你的浏览器（localStorage），不上传。正式报名入口会在 2027-01-01 前公布。

## 🧱 今天开放了什么

| 层 | 将包含 | 状态 |
| :--- | :--- | :---: |
| 规则与任务 | `call-me-when` 离线演示、3 份 recipe、FORMAT 用例、TASKS 01–08 | 整理中 |
| 设备适配 | 事件字段表、录制样例、接入说明 | 计划中 |
| 系统与应用 | 构建说明、依赖 / 版本矩阵、安装与回退 | 计划中 |
| 外壳与扩展 | 可编辑结构源文件、接口图、版本化 BOM | 待结构定稿 |

**目前尚未选定项目级许可。** 硬件、软件、数据、文档与媒体会各自带明确许可、分批发布。在一个文件真正带着许可出现在这里之前，请把它当作公开的「进行中作品」——而不是你可以再分发的开源代码。

## ❓ FAQ

<details>
<summary><b>rePhone 是手机吗？</b></summary>
<p>不是传统手机。它是一台给 Agent 用的口袋 Linux 终端——「重新定义手机」：内置 Wi-Fi 6 + BT 5.2；需要蜂窝或 LoRa 时，用背包加卡。</p>
</details>

<details>
<summary><b>现在能买吗？什么时候发货？</b></summary>
<p>还不能。Early Access 申请 2027-01-01 开放、2027-01-31 23:59（UTC+8）截止。入选后付费购买样机（价格待批）；正式版推出后另赠一台；目标 2027 Q1 发货。</p>
</details>

<details>
<summary><b>Omarchy 是什么？为什么强调键位？</b></summary>
<p>Omarchy 是面向开发者的 Arch Linux + Hyprland 桌面发行版。rePhone 借用它的键位习惯（Super/Ctrl/Alt/Shift + 方向 + Fn 层）和终端气质（btop / Tokyo Night）。键位仍是设计方向，未定稿。</p>
</details>

<details>
<summary><b>「可替换的背包」是什么？</b></summary>
<p>背面到顶部的一块可拆 L 形盖，盖下两个 M.2 位；五个候选方向：Vision / Audio / Radio / DIY / Compute。目前没有针脚表、认证或兼容列表，槽名 ≠ 可互换。</p>
</details>

<details>
<summary><b>「模拟来电」是真的打电话吗？</b></summary>
<p>不是。CALL / DIGEST / LOG / UNKNOWN 是离线规则模拟器的结果：不发起通话、不上传数据、不控制硬件。</p>
</details>

<details>
<summary><b>没有硬件能参与吗？</b></summary>
<p>能。改规则、做复测、投键位票、提背包提案、修文档，都不需要硬件；第一次贡献可以在第一周完成。</p>
</details>

<details>
<summary><b>「跨物种通信器」会翻译动物语言吗？</b></summary>
<p>不会——至少现在不会，也不会这样宣传。它是长期愿景：先把鸟鸣、虫鸣等现场声音变成能回听、能核对的记录；跨物种交流是后续探索，不是翻译能力。</p>
</details>

<details>
<summary><b>表单数据去哪了？</b></summary>
<p>这个静态页面的实验卡只保存在你的浏览器（localStorage），不会上传；正式报名入口开放时会说明数据去向。</p>
</details>

## 📄 许可

**尚未选定项目级许可。** 见[今天开放了什么](#-今天开放了什么)。硬件 / 软件 / 数据 / 文档 / 媒体将逐项发布许可。品牌资产与产品图片需单独审核。

## 🙌 致谢

- [Seeed Studio](https://www.seeedstudio.com/) — 项目归属与社区
- [Omarchy](https://omarchy.org/) — 键位与终端优先的桌面文化来源
- [btop](https://github.com/aristocratos/btop) — 概念视觉里的 Activity Monitor
- [reBot-DevArm](https://github.com/Seeed-Projects/reBot-DevArm) — 开源硬件 README 与路线图的写法参考

## ☎ 联系

问题、反馈、作品卡提交请开 [Issue](https://github.com/256ericpan/rephone2027/issues)；Early Access 请走[落地页实验卡](https://256ericpan.github.io/rephone2027/#application)。

---

<div align="center">
<sub>rePhone 2027 · Interspecies Communicator · 概念稿 / 开发中 · 2026-12-28</sub>
</div>
