# 🎒 rePhone Backpacks

[English](../README.md) · [简体中文](../README_zh.md) · [查看八款背包](https://256ericpan.github.io/rephone2027/#backpacks) · [下载参数对照表](dimensions.csv)

**A1 · 外形与参数预研**　每款背包计划重新设计内部电路板、连接器和外壳。现有设备仅用作外形与性能参考。具体器件、接口和功耗留给原型验证。

![八款背包的背视与侧视草图](../assets/backpacks.svg)

**读图方法**　左侧为背视，右侧为侧视。尺寸按宽 × 高 × 最大厚度排列，单位 mm。八款采用相同比例。尺寸是本轮比较用的空间假设，包含外凸部分，不含主机、共用背盖、线缆和外部设备。开孔与造型为示意。与双摄、侧键、天线和手部的实际间隙尚待整机 CAD 复核。

**A1 concept study.** Each backpack will use custom electronics and a purpose-built enclosure. The views show proposed width, height and maximum depth in millimetres at a common scale. The figures exclude the phone, shared cover, cables and separate field equipment. Fit, power and interfaces still require prototype tests.

## 共用结构

- **载体**　可拆 L 形背盖延伸到顶部。双摄视场、侧滑条、实体开关及插拔空间优先保留。主机共两个普通麦克风，背部零麦克风。四麦阵列随 ARRAY 整件拆装。
- **接口**　主机预留 M.2 Key B 与 Key M 各一处。模组板形、针脚、总线和供电方式待定。换装前断电。
- **电气验证**　单测启动峰值、待机、典型负载、连续运行 30 分钟后的表面温升，再与主机空载对比。各款按最终电源路径核算，不能用传感器功耗代表整套背包。
- **尺寸验证**　先检查装配与握持，再测线缆弯折、拆装和天线遮挡。机械接口确认后再发布可打印结构件。

<!-- AUTO:BEGIN -->

| Backpack | Proposed dimensions | Design direction |
| --- | --- | --- |
| [ARRAY](#array) | 56 × 58 × 12 mm | Four synchronized microphones · 44 mm pitch study |
| [CLIMATE](#climate) | 38 × 54 × 11 mm | Vented temperature and humidity probe · detachable sensing tip |
| [WATCH](#watch) | 42 × 54 × 16 mm | Fixed-focus camera · 5 MP reference · short lens hood |
| [THERMAL](#thermal) | 44 × 52 × 15 mm | 32 × 24 thermal pixels · 55° × 35° study |
| [MESH](#mesh) | 42 × 68 × 12 mm | LoRa radio · integrated antenna window · peer link first |
| [STATION](#station) | 46 × 62 × 17 mm | RS-485 · separate weather station and power supply |
| [TRACE](#trace) | 46 × 62 × 17 mm | Classical CAN · 1 Mbit/s design target · timestamped capture |
| [COMPUTE](#compute) | 52 × 66 × 15 mm | Local vision inference · 320 × 320 comparison workload |

## ARRAY

**声场记录**　维修台上响了一声，来自左边的电源，还是右边的测试仪？

![ARRAY concept](../assets/packs/ARRAY.svg)

| 项目 | A1 设计假设 |
| --- | --- |
| 预估外形 | 56 × 58 × 12 mm |
| 记录 | 带时间标记的声音片段与候选方向。 |
| 参数参考 | 4 个数字麦克风，44 mm 麦间距作为布阵参考。四路 48 kHz、16 bit PCM 的原始净数据率约为 3.07 Mbit/s。 |
| 外形构想 | 四个拾音孔分布在方形面板四角，中心距暂按 44 × 44 mm，水平边距 6 mm、垂直边距 7 mm。四条独立声道采用等长导音孔和软胶隔振，静音键放在侧面。 |
| 定制模组 | 定制同步采音板与音频处理器，共用采样时钟。优先验证四路原始采集、时间戳和回放，再评估测向。指示灯与采音使能联动。随背包拆下全部阵列器件。 |
| 首轮验证 | 距声源 1 m，每隔 30° 录制三次。分别测手持、桌面以及主机扬声器播放时的角度误差和底噪。检查静音和拔除后采集状态。 |

[查看外形](https://256ericpan.github.io/rephone2027/?pack=ARRAY#backpacks) · [返回对照表](#共用结构)

## CLIMATE

**微气候**　育苗盘附近的空气有多湿？把探头移离亮屏发热的机身，再量一次。

![CLIMATE concept](../assets/packs/CLIMATE.svg)

| 项目 | A1 设计假设 |
| --- | --- |
| 预估外形 | 38 × 54 × 11 mm |
| 记录 | 同一时间轴上的温度、相对湿度与测点位置。 |
| 参数参考 | 传感器级精度参考 ±0.2 °C 和 ±1.8 %RH。探头板的初始占位参考 20 × 40 mm，整机精度需另测。 |
| 外形构想 | 上端设置通风百叶，测量端通过窄颈和开槽与电源区隔开。预留短线分体探头，首轮在距机身 100 mm 处做对照。 |
| 定制模组 | 定制温湿度探头和低功耗采集板，探头端完成数字采样。每 10 秒保存一组读数并附校准版本。机身温度单独记录。 |
| 首轮验证 | 同参考仪并排稳定 15 分钟，比较熄屏、亮屏与推理负载的偏差。重复贴背和分体两种安装，记录自热漂移与恢复时间。 |

[查看外形](https://256ericpan.github.io/rephone2027/?pack=CLIMATE#backpacks) · [返回对照表](#共用结构)

## WATCH

**定点观察**　月蛾什么时候落在灯下，又停留了多久？

![WATCH concept](../assets/packs/WATCH.svg)

| 项目 | A1 设计假设 |
| --- | --- |
| 预估外形 | 42 × 54 × 16 mm |
| 记录 | 同一视角下的到访、停留和离开画面，保留原始时间。 |
| 参数参考 | 以 500 万像素定焦镜头为光学参考。先比较 150、300 和 600 mm 工作距离。示例间隔 5 秒，连续一小时可得到 720 帧。 |
| 外形构想 | 圆形短遮光罩设在外侧上部，镜头光轴独立于主机双摄。可调支座锁紧后保留取景刻度，遮光罩计入最大厚度。 |
| 定制模组 | 重排镜头板、曝光控制和本地缓存。保留曝光时间、增益、帧序号与拍摄时间。固定光照下锁定曝光，便于逐帧比对。 |
| 首轮验证 | 同一机位拍静物、局部移动和整幅亮度变化各 10 组。检查遮挡、焦点和时间连续性，并对照主机双摄的取景效果。 |

[查看外形](https://256ericpan.github.io/rephone2027/?pack=WATCH#backpacks) · [返回对照表](#共用结构)

## THERMAL

**热分布**　换了散热片，最热的位置移动了吗？

![THERMAL concept](../assets/packs/THERMAL.svg)

| 项目 | A1 设计假设 |
| --- | --- |
| 预估外形 | 44 × 52 × 15 mm |
| 记录 | 相同负载、机位与色标下的一对温度分布图。 |
| 参数参考 | 32 × 24 热像素，参考视场 55° × 35°。0.5 m 距离的视场约 521 × 315 mm。按每秒 4 张完整温度帧、每像素 16 bit 计算，净载荷 6,144 B/s。 |
| 外形构想 | 红外窗口设在外侧，避开机身热风与手掌。探头和主板分区，前窗先采用开放结构，保护材料需验证对应波段的透过率。 |
| 定制模组 | 定制热阵列采集板，保留原始子帧、坏点表、环境温度与校准记录。完整帧与显示色标分开存储，便于同条件复核。 |
| 首轮验证 | 固定距离、角度和表面材质，静置后连续采集 60 秒。核对实际完整帧数、坏点与漂移，重复装壳前后测试。 |

[查看外形](https://256ericpan.github.io/rephone2027/?pack=THERMAL#backpacks) · [返回对照表](#共用结构)

## MESH

**野外报到**　林间没有蜂窝覆盖，在哪个时间点收到了队友最后一条报到？

![MESH concept](../assets/packs/MESH.svg)

| 项目 | A1 设计假设 |
| --- | --- |
| 预估外形 | 42 × 68 × 12 mm |
| 记录 | 节点代号、接收时间、序号和链路质量。 |
| 参数参考 | 低速 LoRa 收发作为无线参考。首轮按两个独立节点、每条 32 字节应用数据评估。频段、发射功率和占空比随区域版本确定。 |
| 外形构想 | 顶部伸出一段非金属天线窗，射频板紧靠馈点。天线净空与屏蔽区分开，握持区留在下部。图示尺寸仅含背包主体与天线窗。 |
| 定制模组 | 定制低速收发板、匹配网络与电源单元。先验证两点间的短消息，路由和定位单列。节点时间、接收时间和信号强度分别保存。 |
| 首轮验证 | 固定两端位置，在裸板、合壳和握持状态各接收 30 包。记录丢包、重复、时延及发射电流，对端停机后核对最后有效接收时间。 |

[查看外形](https://256ericpan.github.io/rephone2027/?pack=MESH#backpacks) · [返回对照表](#共用结构)

## STATION

**气象站接入**　野雪教练出发前，怎样把固定站点的风速记录和现场笔记放在一起？

![STATION concept](../assets/packs/STATION.svg)

| 项目 | A1 设计假设 |
| --- | --- |
| 预估外形 | 46 × 62 × 17 mm |
| 记录 | 带站点编号、时间、单位和读数来源的气象记录。 |
| 参数参考 | 参考 RS-485 与 Modbus RTU。首轮按单站、每 10 秒采一次评估。串口配置、寄存器与单位由实际站点确认。 |
| 外形构想 | 下方设置带锁接口与线缆固定点。背包只容纳通信和隔离电路，站体、支架与站点电源独立安装。线束由固定支架承重。 |
| 定制模组 | 定制隔离供电与 RS-485 收发电路，预留保护器件空间。只读站点数据。外部站体和加热器使用独立电源，电气隔离能力待验证。 |
| 首轮验证 | 先在室内台架与站点工具分时核对 30 组读数，再检查断线、重连与时间同步。户外使用前另验浪涌、密封与接地。 |

[查看外形](https://256ericpan.github.io/rephone2027/?pack=STATION#backpacks) · [返回对照表](#共用结构)

## TRACE

**机器记录**　Johnny 的机械臂有一颗螺钉没入盘。把到位信号和落料画面对齐，回看那一秒。

![TRACE concept](../assets/packs/TRACE.svg)

| 项目 | A1 设计假设 |
| --- | --- |
| 预估外形 | 46 × 62 × 17 mm |
| 记录 | 带时间戳的设备记录与对应视频帧。 |
| 参数参考 | 以经典 CAN 最高 1 Mbit/s 为总线设计参考。首轮测试 1,000 帧，分别核对顺序、时间偏差和记录缺口。 |
| 外形构想 | 沿用线缆朝下的外形，采用不同防误插键位。接口区、隔离区和记录区分开，外侧护边保护插头，拉力由台架固定点承担。 |
| 定制模组 | 定制只读记录板、隔离电源和硬件时间戳电路。发送通路保持禁用，参考时钟偏差单独记录。先用离线数据开发回放。 |
| 首轮验证 | 独立台架上由分析仪核对冷启动、复位、掉电均无发送与应答，再比对帧序号和时间偏差。未验证前仅使用离线记录。 |

[查看外形](https://256ericpan.github.io/rephone2027/?pack=TRACE#backpacks) · [返回对照表](#共用结构)

## COMPUTE

**边缘视觉**　工作台上的料盘还剩多少零件？让镜头旁的处理器先给出候选位置。

![COMPUTE concept](../assets/packs/COMPUTE.svg)

| 项目 | A1 设计假设 |
| --- | --- |
| 预估外形 | 52 × 66 × 15 mm |
| 记录 | 带位置、置信度和模型版本的检测结果。 |
| 参数参考 | 参考独立视觉处理器与 500 万像素相机。以 320 × 320 RGB 输入、每秒 5 帧作为比较工况，8 bit 每通道的未压缩图像约 1.54 MB/s。 |
| 外形构想 | 镜头和计算区分置。背面以纵向筋条扩大换热面积，内部导热片避开握持区与镜头座。镜头窗口和散热筋计入最大厚度。 |
| 定制模组 | 重新布局视觉处理器、存储与电源管理。短距图像链路留在背包内，主机读取结果与时间戳。模型与量化方案待选。 |
| 首轮验证 | 固定 50 张有料和 50 张空盘图，比较主机与背包两条路径的准确率、P95 延迟、单次正确推理能耗与连续运行温升。 |

[查看外形](https://256ericpan.github.io/rephone2027/?pack=COMPUTE#backpacks) · [返回对照表](#共用结构)

<!-- AUTO:END -->

## 参与设计

[提交现场需求或复测记录](https://github.com/256ericpan/rephone2027/issues/new?template=backpack.md)，注明设计版本、实测条件、未测项目与数据授权。不要上传私人录音、精确坐标或联系方式。

编辑 [packs.json](packs.json) 后在仓库根目录运行 `python3 tools/sync.py`。运行 `python3 tools/sync.py --check` 和 `node tools/test.mjs` 检查尺寸、页面与跳转。
