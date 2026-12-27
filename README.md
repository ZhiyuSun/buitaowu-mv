# 肖战《现在不跳舞要干嘛》MV

一支用 Python 代码画出来的动画 MV，片名「一栋楼」。没有视频素材，也没有图片素材，每一帧都由代码绘制。

> 跨年夜，整栋楼的人都一个人在家，都在等别人先跳。

非官方自制作品，由 AI 协助完成。角色均为原创，片中没有歌手本人形象。

成片规格：1920×1080，30 fps，3 分 33 秒。

## 运行

需要 Python 3.10 以上、ffmpeg，以及系统字体 Noto Sans CJK SC（思源黑体，要有 Black 字重）。

```bash
pip install -r requirements.txt

# 把歌曲和歌词放进 assets/，格式见 assets/README.md
python3 analyze.py     # 分析歌曲，生成均衡器数据
./render.sh            # 渲染全片，输出 out/mv.mp4
```

在 2 核 CPU 上渲染全片约 6 分钟，不需要显卡。

只改了某一段时，不必重渲全片：

```bash
./render.sh "4 5"      # 只重渲染第 4、5 段，每段 400 帧，约 13.3 秒
```

看单帧或联系表。参数是拍号，不是秒：

```bash
python3 film.py one 88 out/frame.png
python3 film.py sheet out/sheet.png 4 84 92 100 116
```

## 文件

| 文件 | 内容 |
|---|---|
| `film.py` | 时间线（`SC` 列出每个镜头的起止拍）和渲染入口 |
| `part1.py` | 前奏、主歌一、副歌一、电梯间奏 |
| `part2.py` | 主歌二、副歌二 |
| `part3.py` | 桥段、停电倒数、副歌三、尾奏 |
| `core.py` | 拍点换算、歌词排版、编舞引擎、公用场景 |
| `scenes.py` | 房间、楼体、整座城市，以及弯曲楼体的 `bend` |
| `kit.py` | 配色、人物骨架、骷髅、动作库 |
| `analyze.py` | 歌曲分析 |
| `poses.py` | 把所有动作画在一张图上 |
| `cover_base.py`、`covers.py` | 各平台封面 |

## 原理

- **按拍计时**：歌曲是 118 BPM，所有镜头和动作都用拍号 `b` 定位，换算公式是 `秒 = 0.5585 + b × 60/118`。换歌要改 `core.py` 里的 `B` 和 `T0`，再重排 `film.py` 的时间线。
- **舞蹈**：`kit.py` 里的每个动作是一组关节角度。`dance()` 在动作之间插值，让动作正好在拍点上到位，并带一点过冲和回弹。
- **歌词**：从 LRC 逐行读取，画成 T 恤、X 光片、窗户灯箱、福字牌等场景里的东西。除片名外，代码里不含歌词文本。

## 字体

- `fonts/pixel.ttf`：[Fusion Pixel](https://github.com/TakWolf/fusion-pixel-font) 12px，SIL OFL 1.1
- `fonts/Anton-Regular.ttf`：Anton，SIL OFL 1.1

许可证全文在 `fonts/` 目录。
