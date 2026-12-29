<div align="center">

# rePhone 2027

**跨物种通信器 · 给 Agent 一台自己的手机。**

[English](README.md)　·　[选择背包](https://256ericpan.github.io/rephone2027/#backpacks)　·　[试一条规则](https://256ericpan.github.io/rephone2027/#simulator)　·　[Early Access](#early-access)

<a href="https://256ericpan.github.io/rephone2027/"><img src="assets/body-2027.jpg" alt="rePhone 正背面概念图，实体全键盘与可拆背盖" width="900"></a>

<sub>外观概念图　 /　 Linux　 /　 RK3576　 /　 54 键全键盘　 /　 可拆背包</sub>

</div>

把 rePhone 留在工作台。机械臂漏放了一颗螺钉，Agent 该记下、稍后汇报，还是马上叫你？**规则由你写。** 换一个背包，它也可以留在灯下记录月蛾，或守在温室里观察湿度。

> **开发者预览** · 现在可以试规则、查模组、打印试装量规。主机与背包仍在设计验证阶段。

## 一分钟试一条规则

打开 [Johnny 的分拣任务](https://256ericpan.github.io/rephone2027/#simulator)，或下载仓库后在本地打开 [index.html](index.html)。三颗螺钉中有一颗没入盘。

| 依次操作 | Agent 的反应 |
| --- | --- |
| 保持默认阈值 2 | **LOG** · 只记日志 |
| 把阈值改成 1 | **CALL** · 模拟来电 |
| 开启勿扰 | **DIGEST** · 稍后汇报 |
| 勾选记录缺失 | **UNKNOWN** · 等待有效数据 |

下载规则 JSON，交给同伴导入复测。浏览器只使用样例事件，不运行传感器模型，不发起通话或控制设备。

## 可替换的背包

每款都从 Seeed Studio 现有模组出发。点**背包名**看器件料号、供电、安装、接线和验收条件，点**样例**试提醒规则。

| 背包 | 参考硬件 | 样例 |
| --- | --- | --- |
| [ARRAY 声源方向](hardware/README.md#array) | reSpeaker XVF3800 · 四麦间距 44 mm | [提示音从哪边传来](https://256ericpan.github.io/rephone2027/?pack=ARRAY#backpacks) |
| [CLIMATE 微气候](hardware/README.md#climate) | Grove SHT40 · 探头板 20 × 40 mm | [育苗架湿度下降](https://256ericpan.github.io/rephone2027/?pack=CLIMATE#backpacks) |
| [WATCH 定点观察](hardware/README.md#watch) | XIAO ESP32S3 Sense · 定焦摄像头 | [回看月蛾访灯](https://256ericpan.github.io/rephone2027/?pack=WATCH#backpacks) |
| [THERMAL 热分布](hardware/README.md#thermal) | Grove MLX90640 · 32 × 24，55° × 35° | [比较换散热片前后的热点](https://256ericpan.github.io/rephone2027/?pack=THERMAL#backpacks) |
| [MESH 离线报到](hardware/README.md#mesh) | Wio-SX1262 + XIAO ESP32S3 · LoRa 点对点 | [查看小组上次报到时间](https://256ericpan.github.io/rephone2027/?pack=MESH#backpacks) |
| [STATION 气象站接入](hardware/README.md#station) | XIAO RS485 + 外置 SenseCAP ONE S1000 V2 | [辨别风速记录是否过期](https://256ericpan.github.io/rephone2027/?pack=STATION#backpacks) |
| [TRACE 台架记录](hardware/README.md#trace) | XIAO CAN · MCP2515 + SN65HVD230 | [复核机械臂到位信号](https://256ericpan.github.io/rephone2027/?pack=TRACE#backpacks) |
| [COMPUTE 视觉推理](hardware/README.md#compute) | Grove Vision AI V2 + OV5647-62 | [复核工位空盘](https://256ericpan.github.io/rephone2027/?pack=COMPUTE#backpacks) |

[核心料表与原厂链接](hardware/BOM.csv) · [试装量规 STL / OpenSCAD](hardware/fit/) · [提交复测记录](https://github.com/256ericpan/rephone2027/issues/new?template=backpack.md)

A0 首件先走 USB 或局域网，两个 M.2 位均保留。载板、针脚和整机功耗仍需验证。**主机共 2 个普通麦克风，背部 0 个。四麦阵列仅随 ARRAY 背包选配。**

<details>
<summary><strong>打印前先比较板框尺寸</strong></summary>

![XIAO 和 Grove SHT40 试装量规，以及 reSpeaker 麦间距示意](assets/fit.svg)

斜线表示量规，绿色表示板框。44 mm 是麦克风间距，阵列夹座按原壳实测尺寸另行设计。

</details>

## 主机规格

| R4 设计目标 | 配置 |
| --- | --- |
| 计算 | RK3576 · 4 × Cortex-A72 最高 2.2 GHz + 4 × Cortex-A53 最高 2.0 GHz · Mali-G52 MC3 · NPU 最高 6 TOPS INT8 |
| 存储 | 8 GB LPDDR5 + 64 GB eMMC，最低选配 4 + 32 GB，microSD / SIM 组合卡槽 |
| 屏幕与输入 | 4.0 英寸 AMOLED · 1080 × 1240 · 800 nits · 54 键全键盘，组合键参考 Omarchy。另有 Agent 键、电源键、自定义开关和侧滑触摸条 |
| 音视频 | 2 × IMX219，单摄 800 万像素、1080p30 · 双麦 · 1 W 扬声器 |
| 连接 | Wi-Fi 6 · 蓝牙 5.4 · NFC · M.2 Key B 与 Key M 各 1 个 |
| USB-C 1 | USB 3.2 Gen 1，5 Gbps · DP 1.4 Alt Mode · PD · OTG / Host / Device |
| USB-C 2 | USB 2.0，480 Mbps · PD · 数据与调试 |
| 系统与电池 | Linux + DSH Runtime · 3000 mAh |

[查看手持概念图](assets/hand-2027.jpg) · 双摄同步、双口并发和续航待实测。

## Early Access

计划 **2027 年 1 月 1 日开放，1 月 31 日 23:59（北京时间）截止**。[实验卡](https://256ericpan.github.io/rephone2027/#application) 仅保存本地草稿。正式报名入口和条款待公布。

<details>
<summary>评审、样机与首周计划</summary>

申请免费。两位评审独立打分，痛点与替代方案 30 分，硬件必要性 25 分，七天实验 25 分，复测材料 20 分。达到 70 分进入讨论。同分优先覆盖新场景与接口。

入选后付费购买并保留样机，价格待定。正式版推出后计划另赠一台，以正式条款为准。目标在 2027 年第一季度发货。收货第 2 天回访首启，第 7 天完成复测，第 21 天分享成果或失败记录。

</details>

## 参与项目

欢迎在 [Issues](https://github.com/256ericpan/rephone2027/issues) 附上模组版本、输入、预期结果和一次失败记录。请先去除个人信息。修改 [packs.json](hardware/packs.json) 后运行 `python3 tools/sync.py` 和 `node tools/test.mjs`。

硬件源文件、设备适配和系统镜像计划分批发布。项目级许可待定，图片与第三方资料另行确认使用权。

[Seeed Studio](https://www.seeedstudio.com/) · [Omarchy](https://omarchy.org/) · [btop](https://github.com/aristocratos/btop) · [reBot-DevArm](https://github.com/Seeed-Projects/reBot-DevArm)
