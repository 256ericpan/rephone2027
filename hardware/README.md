# rePhone · Backpack Lab

[English overview](../README.md) · [中文首页](../README_zh.md) · [交互选型](https://256ericpan.github.io/rephone2027/#backpacks) · [核心料表 CSV](BOM.csv) · [试装量规](fit/) · [提交实测](https://github.com/256ericpan/rephone2027/issues/new?template=backpack.md)

**A0 选型稿** · 下列模组在 Seeed Studio 有产品资料。rePhone 转接、结构、固件和验收均为设计方案，尚未完成整机联调。P0 / P1 / P2 表示建议验证顺序。优先验证 ARRAY 的声学净空、CLIMATE 的自热偏差和 TRACE 的只听边界。

![Board sizes and microphone pitch](../assets/fit.svg)

## 接口与试装

| 部位 | A0 打样方法 | 转入下一版所需证据 |
| --- | --- | --- |
| 载体 | 可拆 L 形盖承载小板托架。底部引线，顶部按用途装探头或天线。双摄、触摸条、开关和按键留空。机身 2 个普通麦克风，背部 0 个 | 实物扫描双摄视场、夹持点、连接器拔插和线缆弯折。概念图不可量尺寸 |
| 接口 | 先用 Linux 工作台跑独立模组，再单件接 USB-C 1 主机口。串口事件为拟开发的桥接固件。WATCH 走局域网，ARRAY 走 USB Audio | 记录设备描述符、固件版、重连、关机和断电行为。C1 用于采集时不同时承诺外屏。C2 调试和充电另测 |
| 供电 | 台架先用有独立供电的 USB 集线器和功率计。检查供电方向，再验证主机直供。断电换件 | 测冷启动、空闲、连续运行 30 min 及最坏负载的峰值电流、电压跌落与温升。记录仪表、采样率、环境温度和主机基线 |
| 两个 M.2 位 | A0 不占 Key B 或 Key M。Grove、XIAO、CSI 与 M.2 接口各自独立 | 等待针脚、电压、卡长、限流、时钟与驱动签核。任何内置方案另画载板 |
| 现场附件 | 空气探头、远端相机与气象站分离安装。室外长线、重载线束不由手机接口承重 | 加做拉力、手握遮挡、进水路径与热漂移验证。当前不声明防护等级、无线距离或续航 |

**如何读卡片**　“器件”取自各款下方的厂商链接。“供电”区分模块数据与整机待测项。安装、触发、样本量、阈值及验收条件均为首轮工程建议。CSV 的数量按单款一套计，另列 MESH 对端和外接站，通用线材与定制件见各卡。采购前复核批次、地区版本和库存。

**如何复测**　在每组中取 3 次独立观察，将满足条件的次数映射到 `count`。缺失或过期优先返回 `UNKNOWN`，未达阈值为 `LOG`，达到阈值后按勿扰状态选择 `DIGEST` 或 `CALL`。网页只模拟最后一步。样本由人设定，实际采集、特征处理和推理仍需开发验证。

<!-- AUTO:BEGIN -->
| Build | Bench goal |
| --- | --- |
| [ARRAY](#array) | Clip-on four-mic pod. Compare a sound cue at twelve angles and keep a replayable clip. Check the USB channel map first. |
| [CLIMATE](#climate) | Move a 20 × 40 mm probe away from the phone. Compare temperature bias with the display idle and active. |
| [WATCH](#watch) | Fix a small camera at the observation point. Save before/after images and flag dropped frames separately from an empty scene. |
| [THERMAL](#thermal) | Compare two heat maps at the same load. Use the narrow 55° × 35° module at 3.3 V and maintain a fixed working distance. |
| [MESH](#mesh) | LoRa peer link. Report the age of the latest message and gaps in sequence numbers. No integrated GNSS or gateway. |
| [STATION](#station) | Connect a separately powered SenseCAP ONE S1000 V2 via a removable RS-485 bridge. Keep the mast, cable load and station supply off the phone. |
| [TRACE](#trace) | Observe Classical CAN on a separate bench. Require independent proof of silence at boot, during use and on disconnect before any connection to equipment. |
| [COMPUTE](#compute) | Run detection next to the camera. Compare accuracy, full-path latency and energy per valid event against the onboard NPU. |

## ARRAY

**声源方向 · P0**　维修台哪边响了？保留提示音片段，标出可能的声源方向。

[1 × reSpeaker XVF3800 4-Mic Array 44 mm with Case · 100020767](https://www.seeedstudio.com/reSpeaker-XMOS-XVF3800-4-Mics-Array-44mm-With-Case-p-7087.html)

`4 × PDM MEMS → XVF3800 → USB Audio 2.0 + 控制 → C1`

| 项目 | A0 |
| --- | --- |
| 器件 | 四麦环形阵列，44 mm 为麦间距。USB 固件支持回声消除、语音活动检测与到达方向估计。外壳直径和高度待量。 |
| 供电 | USB-C 5 V 单路。关闭灯环、灯环点亮和录音分别测峰值。此料号不含扬声器扩展板或 XIAO。 |
| 安装 | 保留原壳，顶侧可拆夹座配软垫，标出机头 0°。夹持下缘，避开声孔、静音键、指示灯和相机视场。振动大时改桌面小脚架。 |
| 配套 | USB 数据线、带方向刻度的夹座、隔振垫。先读录音设备描述符，记录固件、采样率与通道映射。四个麦克风不保证四路原始 USB 音轨。 |
| 事件 | 按键授权后取 3 个独立声段，每段只标一次。先用语音校准方向，再单测提示音。低置信度只留音频，静音或丢流置 UNKNOWN。 |
| 验收 | 固定 1 m，每隔 30° 录 3 次，共 36 次。报告环形角误差中位数、无方向次数和误报。静音再做 3 次，新增录音须为 0。 |

[试一条规则](https://256ericpan.github.io/rephone2027/?pack=ARRAY#backpacks) · [阵列与固件](https://wiki.seeedstudio.com/respeaker_44mm_introduction/) · [返回选型](#接口与试装)

## CLIMATE

**微气候 · P0**　育苗架湿度下降，是空气变干了，还是机身发热影响了探头？

[1 × Grove SHT40 · 101021032](https://www.seeedstudio.com/Grove-Temp-Humi-Sensor-SHT40-p-5384.html) · [1 × XIAO ESP32S3 · 113991114](https://www.seeedstudio.com/XIAO-ESP32S3-p-5627.html)

`SHT40 → 3.3 V I²C → XIAO ESP32S3 → USB CDC → C1`

| 项目 | A0 |
| --- | --- |
| 器件 | 探头板 20 × 40 mm。Seeed 标称温度 ±0.2 °C、相对湿度 ±1.8 %RH。装壳后需重新评估误差。 |
| 供电 | XIAO 由 USB 5 V 供电。传感器选 3.3 V。模块资料给出平均 32 µA、空闲 1.2 µA，不含桥板、稳压和 USB。 |
| 安装 | 探头移至通风白色百叶罩，首件离机身 100 mm，避开阳光和手掌。背夹只留桥板。传感器开口远离胶、壳壁与冷凝路径。 |
| 配套 | Grove 转接线接 SDA D4、SCL D5、3V3、GND。首轮 100 kHz，核对上拉电压和总线波形。长距离改为近端采集后传数字事件。 |
| 事件 | 每 10 s 取样，每分钟计算一次湿度中位数，连续观察 3 分钟。每窗至少 4 个有效点。统计低于用户下限的窗口，缺窗置 UNKNOWN。 |
| 验收 | 与独立参考表并排稳定 15 min，再各做 15 min 熄屏与高负载实验。记录两阶段温差偏移，变化超过 0.5 °C 就重做隔热。拔线不得报 0 %RH。 |

[试一条规则](https://256ericpan.github.io/rephone2027/?pack=CLIMATE#backpacks) · [SHT40 参数](https://wiki.seeedstudio.com/Grove-SHT4x/) · [桥板引脚](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) · [返回选型](#接口与试装)

## WATCH

**定点观察 · P1**　镜头对准灯下白布。第二天，只复查出现变化的照片对。

[1 × XIAO ESP32S3 Sense · 113991115](https://www.seeedstudio.com/XIAO-ESP32S3-Sense-p-5639.html)

`定焦镜头 → XIAO ESP32S3 Sense → Wi-Fi 局域网 → rePhone`

| 项目 | A0 |
| --- | --- |
| 器件 | 含扩展板 21 × 17.8 × 15 mm。按定焦 OV5640 设计，到货读取传感器 ID，过渡批次可能为 OV3660。先用自带双摄验证取景需求。 |
| 供电 | USB-C 5 V。官方 Webcam Web 示例平均约 140 mA，抓拍峰值约 347 mA，折合约 0.70 / 1.74 W。独立支架用独立电源。 |
| 安装 | 旋转夹固定到灯架，遮光罩外沿不入画。先试 150 / 300 / 600 mm 三个工作距离，按目标占画面比例和清晰度选定。15 mm 未计支架、插头和散热片。 |
| 配套 | 数字相机支架、供电线与匹配天线。Wi-Fi 仅走受控局域网，演示用官方相机示例。停用附件麦克风。USB 直出 UVC 视频仍需额外固件验证。 |
| 事件 | 每 5 s 一帧，锁曝光或记录曝光值。排除整幅画面的亮度突变，再比较同一区域的相邻帧。保留时间与原帧对，缺帧标 UNKNOWN，不自动判定物种。 |
| 验收 | 拍 10 组静止、10 组移动和 10 组光照变化的照片对，分别报告误触发和漏检。另拔电一次，断连期间不重复上一次照片。 |

[试一条规则](https://256ericpan.github.io/rephone2027/?pack=WATCH#backpacks) · [相机批次与功耗](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) · [返回选型](#接口与试装)

## THERMAL

**热分布 · P1**　同一块开发板换了散热片，原来的热点还在吗？对比同负载下的热图。

[1 × Grove MLX90640 55° · 114020141](https://www.seeedstudio.com/Grove-Thermal-Imaging-Camera-IR-Array-MLX90640-55-degree-p-4335.html) · [1 × XIAO ESP32S3 · 113991114](https://www.seeedstudio.com/XIAO-ESP32S3-p-5627.html)

`MLX90640 → I²C 0x33 → XIAO ESP32S3 → USB CDC → C1`

| 项目 | A0 |
| --- | --- |
| 器件 | 32 × 24 像素，55° × 35°，标称刷新率 0.5–64 Hz。0.5 m 处的几何视场约 521 × 315 mm，按 2d × tan(FOV/2) 估算。 |
| 供电 | 该 SKU 产品页为 3.0–3.6 V、约 18 mA。系列 Wiki 表列 3.3–5 V。两者取交集，探头和 I²C 均用 3.3 V，约 59 mW 仅计探头。 |
| 安装 | 探头装在前伸开窗座，避开手和机身热气流。窗口不加普通透明盖板。锁定距离和角度，在机外固定支架上做首次标定。 |
| 配套 | Grove 转接线接 D4 / D5、3V3、GND。目标 4 张完整温度帧/s，每像素 16 位，净载荷 6,144 B/s。实测双子帧拼接与丢帧。 |
| 事件 | 以 5 s 为一窗，每窗至少 16 张完整帧。每个有效窗口比较指定区域中位数与基线的差值，连续取 3 窗。遮挡、有效帧不足或基线未就绪置 UNKNOWN。只作相对比较。 |
| 验收 | 在 0.5 m 固定漫反射靶，采 60 s，目标 240 张整帧。报告实际帧率、坏点与漂移。断开探头后，旧热图必须标为过期。 |

[试一条规则](https://256ericpan.github.io/rephone2027/?pack=THERMAL#backpacks) · [系列对照](https://wiki.seeedstudio.com/Grove-Thermal-Imaging-Camera-IR-Array/) · [桥板引脚](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) · [返回选型](#接口与试装)

## MESH

**离线报到 · P1**　野外小组最后一次报到是什么时候？显示最近收到的序号和时间，保留失联状态。

[1 × Wio-SX1262 with XIAO ESP32S3 · 102010611](https://www.seeedstudio.com/Wio-SX1262-with-XIAO-ESP32S3-p-5982.html)

`独立同频节点 ⇢ LoRa ⇢ SX1262 → SPI → XIAO ESP32S3 → USB CDC → C1`

| 项目 | A0 |
| --- | --- |
| 器件 | 套件板面 21 × 17.8 mm，射频覆盖 862–930 MHz。首版仅验证点对点报到。定位、网关和多跳路由均需另行实现。 |
| 供电 | USB-C 5 V。分别记录待机、接收与发射峰值，注明频段、发射功率、空中时长和固件版本。禁止用待机值推算整机续航。 |
| 安装 | 顶部非金属支架固定匹配的 U.FL 天线，馈线做应力释放。对比裸板、装壳和手握时的丢包率。只在当地允许的频段和条件下验证。 |
| 配套 | 同套件再备 1 套作独立对端，另配两端匹配天线和对端电源。接收端只保存匿名节点 ID、递增序号、RSSI、SNR 和接收时间。 |
| 事件 | 示例每 60 s 报到。在线时统计最近 3 个报到是否比约定时间晚 10 s 以上。超过 180 s 没有新报文显示上次时间并置 UNKNOWN，不能由此推断人员位置。 |
| 验收 | 在固定点各收 30 包，再暂停对端 3 min 以上。记录收包率、重复包和恢复时间。旧序号重放不得刷新最近报到时间。无固定距离承诺。 |

[试一条规则](https://256ericpan.github.io/rephone2027/?pack=MESH#backpacks) · [套件规格](https://wiki.seeedstudio.com/wio_sx1262_with_xiao_esp32s3_kit/) · [返回选型](#接口与试装)

## STATION

**气象站接入 · P1**　雪场巡检时，读取固定气象站的风速与更新时间。拔线后让过期状态一眼可见。

[1 × RS485 Breakout Board for XIAO · 113991354](https://www.seeedstudio.com/RS485-Breakout-Board-for-XIAO-p-6306.html) · [1 × XIAO ESP32C3 · 113991054](https://www.seeedstudio.com/Seeed-XIAO-ESP32C3-p-5431.html) · [1 × SenseCAP ONE S1000 V2 · 101991024](https://wiki.seeedstudio.com/Getting_Started_with_SenseCAP_ONE_Compact_Weather_Sensor/)

`S1000 V2 → M12 / RS-485 Modbus RTU → XIAO RS485 → ESP32C3 → USB → C1`

| 项目 | A0 |
| --- | --- |
| 器件 | 站体 SKU 101991024，V1 为 101990902。M12 八针线转 A / B / GND。按站体配置核对地址、串口参数、风速寄存器和单位。 |
| 供电 | 桥板提供 5 V 或 12 V 输入选项。原型仅从 XIAO USB 5 V 给桥板供电，先核对开关与反灌。站体和加热器按站点手册独立供电，禁止接入手机电源。 |
| 安装 | 背包只装桥板。端子朝下，线缆夹在固定底座，预留滴水弯。首版用于干燥同地台架。户外长线需另验隔离、防浪涌和防水。 |
| 配套 | 另备站体配套 M12 线、站点电源和固定架。按官方例程用 D5 RX / D4 TX、自动换向。9600 8N1 仅作桥板示例，最终跟随站点配置。只读输入寄存器。 |
| 事件 | 每 10 s 请求一次。对比最近三次有效风速与用户设置，不把无效值换算为静风。连续两次超时标为过期，返回 UNKNOWN。 |
| 验收 | 与站点配置工具分时读取同一稳定量，核对单位和缩放。回放 30 条已知记录及两次超时，核对过期标记与恢复。不可并挂两个主站。 |

[试一条规则](https://256ericpan.github.io/rephone2027/?pack=STATION#backpacks) · [转接板与例程](https://wiki.seeedstudio.com/XIAO-RS485-Expansion-Board/) · [站点接线与协议](https://wiki.seeedstudio.com/Getting_Started_with_SenseCAP_ONE_Compact_Weather_Sensor/) · [返回选型](#接口与试装)

## TRACE

**台架记录 · P0**　机械臂三次分拣中，哪一次缺少到位信号？把台架日志与动作时间对齐。

[1 × CAN Bus Breakout Board for XIAO · 105100001](https://www.seeedstudio.com/Seeed-Studio-CAN-Bus-Breakout-Board-for-XIAO-and-QT-Py-p-5702.html) · [1 × XIAO ESP32S3 · 113991114](https://www.seeedstudio.com/XIAO-ESP32S3-p-5627.html)

`台架 CAN → SN65HVD230 → MCP2515 → SPI → XIAO ESP32S3 → USB CDC → C1`

| 项目 | A0 |
| --- | --- |
| 器件 | MCP2515 控制器、SN65HVD230 收发器，经典 CAN 最高 1 Mbit/s。P1 可配置 120 Ω 终端，默认开路。无 CAN FD 或电气隔离承诺。 |
| 供电 | USB 5 V 供 XIAO，核对扩展板电源脚。总线不向手机供电。首件只接受独立低压测试台，不接车辆、生产机械或带电现场。 |
| 安装 | 接线端子向外，护罩分隔线头与主板。双绞线在台架端固定。先复核测试台已有两端终端，旁路记录器默认不再增加终端。 |
| 配套 | 另备两节点测试台和独立分析仪。先离线复放日志。实物须实现只听模式并验证上电、复位和掉电均无发送与 ACK。未验证前保持物理断开。 |
| 事件 | 按三个已知周期核对到位事件。只有完整记录内的超时才计一次异常。记录器溢出或时钟不同步置 UNKNOWN，禁止自动控制机械臂。 |
| 验收 | 基准台架生成 1,000 帧并比对时间、遗漏与重复。独立分析仪核对所有电源状态，任何主动发送或 ACK 均停止接入。 |

[试一条规则](https://256ericpan.github.io/rephone2027/?pack=TRACE#backpacks) · [控制器与终端](https://wiki.seeedstudio.com/xiao-can-bus-expansion/) · [桥板引脚](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) · [返回选型](#接口与试装)

## COMPUTE

**视觉推理 · P2**　工位料盘是否空了？先让小板报检测框，再比较它与主机直接推理的成本。

[1 × Grove Vision AI Module V2 · 101021112](https://www.seeedstudio.com/Grove-Vision-AI-Module-V2-p-5851.html) · [1 × OV5647-62 CSI · 114110127](https://www.seeedstudio.com/Grove-Vision-AI-V2-Kit-p-5852.html) · [1 × XIAO ESP32S3 · 113991114](https://www.seeedstudio.com/XIAO-ESP32S3-p-5627.html)

`OV5647-62 → CSI → Grove Vision AI V2 → I²C 0x62 → XIAO ESP32S3 → USB CDC → C1`

| 项目 | A0 |
| --- | --- |
| 器件 | Himax WiseEye2 HX6538，双 Cortex-M55 与 Ethos-U55。独立 CSI 相机另配。0x62 为结果接口，图像调试走模块 USB 串口。 |
| 供电 | 拟从 XIAO USB 5 V 单点供电，按套件接法核对板间电源。调试时分开验证两块板，禁止未经确认并接双 USB 供电。整套峰值待测。 |
| 安装 | 镜头独立定位，CSI 软排线做圆弧与固定压片，避开卡扣。保留烧录口和复位键。先测堆叠高度，再决定平铺还是叠放。 |
| 配套 | 匹配的 CSI 排线、镜头固定座。用 Seeed SSCMA 库读检测框、类别和分数。记录模型版本、量化方式和输入尺寸，默认不保存现场原图。 |
| 事件 | 先在固定 ROI 内验证自备料盘模型。每秒取 5 帧，至少 4 帧判空才计 1 次候选，连续取 3 个窗口。模型未加载、图像过暗或结果超时置 UNKNOWN。附加板的算力不与主机 TOPS 相加。 |
| 验收 | 各取 50 张有料和空盘图，固定划分与标注。两条路径分别报告误报、漏报、端到端 P95 和每次正确事件能耗。无明确收益则保留主机方案。 |

[试一条规则](https://256ericpan.github.io/rephone2027/?pack=COMPUTE#backpacks) · [相机支持](https://wiki.seeedstudio.com/Grove-vision-ai-v2-camera-supported/) · [结果接口](https://wiki.seeedstudio.com/grove_vision_ai_v2_software_support/) · [安装说明](https://wiki.seeedstudio.com/grove_vision_ai_v2/) · [返回选型](#接口与试装)
<!-- AUTO:END -->

## 贡献与核对

- 选型依据见 [Seeed XIAO 型号表](https://files.seeedstudio.com/wiki/Seeeduino-XIAO/res/PCN-XIAO_Series_Packaging_Upgrade.pdf) 和各卡链接。主机目标见 [R4 规格](../README_zh.md#主机规格)。
- 修改 [packs.json](packs.json) 后，在仓库根目录运行 `python3 tools/sync.py` 同步网页、卡片和 CSV。运行 `python3 tools/sync.py --check` 检查一致性，`node tools/test.mjs` 检查模拟规则。
- 欢迎提交去标识的失败样本、参考读数和改版建议。请移除定位、声音、人脸、凭据和联系方式。硬件图纸、固件与项目许可仍待逐项确认。
