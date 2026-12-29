# A0 · Outline gauges / 板框试装量规

[Backpack Lab](../README.md) · [OpenSCAD source](gauge.scad)

![Nominal envelopes, in mm](../../assets/fit.svg)

Check printer clearance on a dummy blank first. The gauges are open, unpowered test fixtures. They have no retention, electrical protection or attachment to the phone.

| STL · mm | 目标板宽 × 长 | 内框 | 外框 | 资料 |
| --- | --- | --- | --- | --- |
| [XIAO.stl](XIAO.stl) | 17.8 × 21 | 18.5 × 21.7 | 23.3 × 26.5 | [XIAO ESP32S3 / Sense](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) |
| [SHT40.stl](SHT40.stl) | 20 × 40 | 20.7 × 40.7 | 25.5 × 45.5 | [Grove SHT40](https://wiki.seeedstudio.com/Grove-SHT4x/) |

1. 首轮建议用 0.4 mm 喷嘴、0.2 mm 层高，平放、原比例、无支撑打印。检查切片单位为 mm。总高 3.2，底边厚 1.4，承托唇宽 1.4，侧壁厚 2.4，两端试开口宽 13。开口为设计假设。
2. 冷却后量内框，代入 **单边实隙 =（实测内框 − 实测板宽或板长）÷ 2**。先试同尺寸空白片。检查毛刺、板底焊点、排针和插头干涉。只试断电板，不压入或通电。
3. 记录材料、方向、板卡版本、实测长宽和可拆性。若不合，修改单边间隙 `gap` 再切片。开口宽度 `opening` 和形状需按插头复核。量规不能确认堆叠高度、视场或锁紧能力。

```sh
openscad -D 'board="XIAO"'  -D 'gap=0.35' -o XIAO.stl  gauge.scad
openscad -D 'board="SHT40"' -D 'gap=0.35' -o SHT40.stl gauge.scad
```

ARRAY 的 44 mm 是[麦克风间距](https://wiki.seeedstudio.com/respeaker_44mm_introduction/)。拿到原壳后测外径、高度、静音键行程和 USB 插头包络，再画夹座。
