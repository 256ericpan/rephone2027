<div align="center">

# 📱 rePhone 2027

**Interspecies Communicator · 跨物种通信器**

**Redefine the next phone with your agent, for every species, to everywhere.**
**和你的 Agent 一起重新定义手机，为每一个物种，到每一个地方。**

<img src="./assets/body-2027.jpg" alt="rePhone 2027 概念参考：透明磨砂壳、荧光黄绿按键、上屏下全键盘、背面可拆扩展模块" width="900">

[![Project progress](https://img.shields.io/badge/2027-Project%20progress-226052.svg)](#roadmap)
[![Platform: RK3576 · 6 TOPS NPU](https://img.shields.io/badge/Platform-RK3576%20%C2%B7%206%20TOPS%20NPU-205791.svg)](#specs)
[![OS: Linux + DSH Runtime](https://img.shields.io/badge/OS-Linux%20%2B%20DSH%20Runtime-0E7490.svg)](#specs)
[![Keyboard · 54 keys](https://img.shields.io/badge/Keyboard-54%20keys-6B4A9C.svg)](#specs)
[![Backpack · 8 concepts](https://img.shields.io/badge/Backpack-8%20concepts-A14C23.svg)](#backpacks)

<!-- COMMUNITY:BEGIN -->
[Blog](https://www.seeedstudio.com/blog/tag/rephone/) · [Discord](https://discord.com/channels/862602258452578314/1587641169964302366) · [GitHub](https://github.com/256ericpan/rephone2027) · **[申请 Early Access](https://rephone-interspecies.seeedstudio-2069.chatgpt.site/?apply=1&utm_source=github#apply)**
<!-- COMMUNITY:END -->

[项目主页](https://256ericpan.github.io/rephone2027/) · [English](README.md) · [简体中文](README_zh.md)

</div>

---

<!-- STATUS:BEGIN -->
> **[项目进度](#roadmap) · 硬件设计中**　2026年12月31日
> 低功耗管理采用 RK3576 片上 PMU。下一步用 3D 打印外壳试装键盘，核对双 USB-C 开孔。
<!-- STATUS:END -->

## 📑 目录

- [📖 简介](#intro)
- [🧭 四个关键词](#pillars)
- [🗺️ 项目进度](#roadmap)
- [⚙️ 规格](#specs)
- [🎒 可替换的背包](#backpacks)
- [🌟 社区作品墙](#community)
- [📝 Early Access](#early-access)
- [🧱 今天开放了什么](#open)
- [❓ FAQ](#faq)
- [📄 许可](#license)
- [🙌 致谢](#credits)
- [☎ 联系](#contact)

---

<a id="intro"></a>

## 📖 简介

**rePhone 2027** 是一台为常驻 Agent 打造的口袋 Linux 终端。它把 **Agent 中转站、隐私保险箱和现场感官终端** 装进一台手持设备。

**你带着手机走，rePhone 留在现场。**

夜里，叶知微把它架在灯下，对准一小块白布。清晨，她想翻看的，是月蛾落下、停留、再振翅离开的那几张照片。换上另一个背包，它又可以回到 Johnny 的工作台，把机械臂的动作和料盘里的画面对齐。

<a id="pillars"></a>

## 🧭 四个关键词

| 方向 | 设计目标 | 现在可以参与 |
| :--- | :--- | :--- |
| 🔓 **开源计划** | 应用、适配、系统与外壳分层开放 | [查看开放进度](#open) |
| ⌨️ **掌上 Linux** | 用 54 键全键盘写命令，接屏继续工作 | [查看手持概念图](assets/hand-2027.jpg) |
| 🎒 **可替换的背包** | 换上专用的镜头、麦克风阵列或现场接口 | [比较八款背包](#backpacks) |
| 🤖 **Agent Native** | 用键盘交代任务，回到原始照片、声音和设备记录核对结果 | [设计七天实验](https://256ericpan.github.io/rephone2027/#application) |

<a id="roadmap"></a>

## 🗺️ 项目进度

<!-- PROGRESS:BEGIN -->
| 年份 | 日期 | 项目节点 |
| --- | --- | --- |
| 2026 | 8 月 19 日 | 产品策划启动 |
|  | 11 月 22 日 | 预研启动 |
| 2027 年目标 | 1 月 4 日 | 研发启动 |
|  | **CES 后** | **发布 · Early Access** |
|  | 3 月 5 日 | 工程验证 · 200 台 |
|  | 4 月 12 日 | 设计验证 · DVT |
|  | 6 月 7 日 | 试产完成 |
|  | **6 月 16 日** | **量产启动，正式发售并开放首批预订** |
|  | 7 月 1 日 | 首批量产完成 |

**Early Access** · 1 月 31 日 23:59（北京时间）截止申请。样机通过验证后，计划于第一季度寄出。
<!-- PROGRESS:END -->

<a id="specs"></a>

## ⚙️ 规格

| R4 设计目标 | 配置 |
| --- | --- |
| 计算 | RK3576 · 4 × Cortex-A72 最高 2.2 GHz + 4 × Cortex-A53 最高 2.0 GHz · Mali-G52 MC3 · NPU 最高 6 TOPS INT8 · 片上 PMU 管理低功耗 |
| 存储 | 8 GB LPDDR5 + 64 GB eMMC，最低选配 4 + 32 GB，microSD / SIM 组合卡槽 |
| 屏幕与输入 | 4.0 英寸 AMOLED · 1080 × 1240 · 800 nits · 54 键全键盘，计划提供可选的 Omarchy 风格键位预设。另有 Agent 键、电源键、自定义开关和侧滑触摸条 |
| 音视频 | 2 × IMX219，单摄 800 万像素、1080p30 · 双麦 · 1 W 扬声器 |
| 连接 | Wi-Fi 6 · 蓝牙 5.4 · NFC · M.2 Key B 与 Key M 各 1 个 |
| USB-C 1 | USB 3.2 Gen 1，5 Gbps · DP 1.4 Alt Mode · PD · OTG / Host / Device |
| USB-C 2 | USB 2.0，480 Mbps · PD · 数据与调试 |
| 系统与电池 | Linux + DSH Runtime · 3000 mAh |

[查看手持概念图](assets/hand-2027.jpg) · 双摄同步、双口并发和续航待实测。

<a id="backpacks"></a>

## 🎒 可替换的背包

<!-- VOTE:BEGIN -->
[为你想要的背包投票，或提交新建议](https://rephone-interspecies.seeedstudio-2069.chatgpt.site/?vote=1&utm_source=github#vote) · 主页需访问密码
<!-- VOTE:END -->

一块可拆卸的 **L 形背盖** 从机背延伸到顶部。镜头需要视野，麦克风需要声道，天线需要净空。每款背包都会围绕自己的任务重新设计内部模组。

![八款背包的同尺度背视与侧视构想](assets/backpacks.svg)

*外形草图 · 尺寸为比较用的设计假设。主机共 2 个普通麦克风，背部 0 个。四麦阵列仅在 ARRAY 选配背包内。*

| 方向 | 背包 | 现场任务 |
| :--- | :--- | :--- |
| **Vision** | [WATCH](hardware/README.md#watch) · [THERMAL](hardware/README.md#thermal) | 回看月蛾访灯，比较换散热片前后的热点 |
| **Audio** | [ARRAY](hardware/README.md#array) | 分辨工作台上提示音的方向 |
| **Radio** | [MESH](hardware/README.md#mesh) | 在林间查看队友最后一次报到时间 |
| **Field I/O** | [CLIMATE](hardware/README.md#climate) · [STATION](hardware/README.md#station) · [TRACE](hardware/README.md#trace) | 记录微气候、读气象站、对时机器日志 |
| **Compute** | [COMPUTE](hardware/README.md#compute) | 在镜头旁清点零件，核对机内推理的能耗与延迟 |

<a id="community"></a>

## 🌟 社区作品墙

**Build 00 · Johnny 的第三颗螺钉去哪了？**　*团队实验构想*

三次抓取，料盘里只有两颗螺钉。把到位信号与落料视频放在同一条时间线上，回看夹爪张开的那一刻。请另一位同伴只看你的记录，独立判断螺钉落在哪里。

[提交你的作品](https://github.com/256ericpan/rephone2027/issues/new?template=backpack.md) · 写清实验条件、现象和同伴的复测结果。失败的实验也欢迎。

<a id="early-access"></a>

## 📝 Early Access

计划于 **CES 2027 后开放申请，1 月 31 日 23:59（北京时间）截止**。[实验卡](https://256ericpan.github.io/rephone2027/#application) 仅保存本地草稿。进入申请表需主页访问密码。

<details>
<summary>评审、样机与首周计划</summary>

申请免费。两位评审独立打分，痛点与替代方案 30 分，硬件必要性 25 分，七天实验 25 分，复测材料 20 分。达到 70 分进入讨论。同分优先覆盖新场景与接口。

入选后付费购买并保留样机，价格待定。正式版推出后计划另赠一台，以正式条款为准。样机通过验证后，目标于 2027 年第一季度寄出。收货第 2 天回访首启，第 7 天完成复测，第 21 天分享成果或失败记录。

</details>

<a id="open"></a>

## 🧱 今天开放了什么

已公开[网页源码](index.html)、[背包设计说明](hardware/README.md)和[外形参数](hardware/dimensions.csv)。设备适配、系统镜像及机械源文件计划分批发布。

<a id="faq"></a>

## ❓ FAQ

<details>
<summary><b>跨物种通信器能翻译动物语言吗？</b></summary>
<p>目前的目标是保存能回听、能核对的现场记录。动物语言翻译仍是探索方向。</p>
</details>

<details>
<summary><b>背包能直接安装市售板卡吗？</b></summary>
<p>内部模组会重新设计。两个 M.2 位的针脚、总线与供电还要验证。</p>
</details>

<details>
<summary><b>没有样机怎么参与？</b></summary>
<p>选一个熟悉的现场，写下要观察的对象、希望得到的记录和一周内可以复测的实验。</p>
</details>

<a id="license"></a>

## 📄 许可

项目级许可待定。硬件、软件、文档、数据与媒体将逐项确认使用范围。

<a id="credits"></a>

## 🙌 致谢

[Seeed Studio](https://www.seeedstudio.com/) · [btop](https://github.com/aristocratos/btop) · [reBot-DevArm](https://github.com/Seeed-Projects/reBot-DevArm)

<a id="contact"></a>

## ☎ 联系

[问题与作品](https://github.com/256ericpan/rephone2027/issues) · [实验卡草稿](https://256ericpan.github.io/rephone2027/#application)

---

<div align="center">
<sub>rePhone 2027 · Interspecies Communicator</sub>
</div>
