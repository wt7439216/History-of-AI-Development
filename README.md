# 一口气看完 AI 发展史（1943 — 2026.12.19）

![AI 发展史封面](assets/cover_16x9.jpg)

> **ChatGPT 之前 79 年，之后 1,480 天。**  
> 一条不断延伸的时间轴，用纯代码实时渲染从 1943 年麦卡洛克–皮茨人工神经元到 2026 年 12 月 19 日的 AI 发展史（4K 60fps），并配套离线交互式时间线与出处索引网页。

---

## 核心亮点

- **全量实时代码渲染（4K60 / 1080p60）**：基于 Python + **ModernGL 16-bit 浮点离屏渲染**、解析式 OpenGL SDF 矢量描边与光晕、GPU 端 BT.709 YUV420p 打包 + 三角分布抖动（TPDF Dither）抗色带，直接管道输出至 `h264_nvenc`。
- **完整单遍原曲卡点（05:43 / 20,554 帧 / 160 整小节）**：51 个主里程碑全部精准对齐整小节重拍，借曲中唯一能量低谷（Bar 74–75）设置全屏倒数停顿「**时间，开始加速了。**」，Bar 76 重拍炸出 ChatGPT 拐点。
- **动态视觉加速设计**：
  - 封面与视频第 0 帧 100% 构图一致，且主体严格落于 **16:9 / 4:3 双比例安全区**（避开 B 站双端时长角标）；
  - 时间指针采用 **70% 停留 + 30% 滑行** 曲线，保证左侧事件日期与右上角时钟清晰同步；
  - 右下角同期进展随时代自动提速（2022 前 2 行 → 2023–24 年 3 行 → 2025–26 年 5 行 1 拍快闪流）；
  - 全片 **136 条核实史料**（51 主节点 + 85 同期进展），涵盖图灵测试 75 年回收（2025.03 73% 通过）、2024 诺贝尔物理+化学双奖、DeepSeek-R1 `<think>` 公开思维链与蒸馏、METR 4.3 个月翻倍曲线、Seedance 2.0、Claude Mythos 安全拐点，直到 2026 年底黎曼猜想与无外力 3D 流体方程公告、单日 12 篇手稿（同框合并展示）、比尔猜想、三维量子存储、270 条生物学猜想与 GPT-Live-1.2。
- **动态混音与手机外放适配**：内置 `scipy` 声学重混——两次 AI 寒冬施加 1350 Hz 低通滤镜、ChatGPT 前 2 小节滤镜回拉 + Riser 蓄力、重拍瞬态侧链压低（Ducking）+ 中高频可闻合成音效、`-1.0 dBTP` 真峰值限幅与 2.0 秒音画同步淡出。
- **离线互动查阅页**：自动生成带播放高亮联动、按主题/日期/关键词筛选、论文原链展开的 `时间线与出处.html`，以及 19 个 MP4 原生章节标记。

---

## 目录结构

```text
History-of-AI-Development/
├── README.md                 # 项目说明
├── LICENSE                   # 本仓库 MIT 许可
├── LICENSE-upstream.txt      # 上游仓库 MIT 许可（Nyarlathoteppppp/video-claude）
├── requirements.txt          # Python 依赖清单
├── rebuild.ps1               # Windows 一键全量渲染脚本（输出到 ./output/）
├── copy.md                   # B 站投稿标题、简介与精确章节时间戳
├── assets/
│   ├── cover_16x9.jpg        # 16:9 封面预览
│   └── cover_4x3.jpg         # 4:3 封面预览
└── src/
    ├── stage.py              # ModernGL 16-bit 浮点 SDF 渲染引擎与字体图集
    ├── space.glsl            # 程序化暗金星空背景着色器
    ├── forms.vert            # 实例化几何顶点着色器
    ├── forms.frag            # SDF 图形 + Mark I 蓝图反相 / 深蓝暗角调色片元着色器
    ├── pack.glsl             # GPU BT.709 YUV420p + TPDF 抗色带抖动打包器
    ├── track.py              # 160 小节节拍网格、曲线映射、冷开场封面、静停与加速流
    ├── make.py               # 主帧合成、NVENC 4K60 编码与双比例封面导出
    ├── exhibits.py           # 1943–2022 定制矢量动图（含 AlphaGo 第 2 局真实 SGF 前 37 手）
    ├── later.py              # 2023–2026 定制动图（含 DeepSeek-R1 思维链、Genie 4 世界模型等）
    ├── science.py            # 诺贝尔双奖、图灵测试、METR、Seedance、Mythos、黎曼、12 篇手稿、270 生物猜想
    ├── mix.py                # 动态 BGM 滤波/压低与自合成音效混音母带
    ├── analyze_bgm.py        # 节拍与能量分析工具（来自上游 MIT 仓库）
    ├── indexer.py            # FFmpeg 章节元数据与交互式 HTML 生成器
    ├── export.py             # 4K60 封装与 CUDA Lanczos 1080p60 转码
    ├── viewer.html           # 离线交互式时间线网页模板
    ├── events.txt            # 51 个主里程碑分镜表（整小节拍点、文案、回响与领域标签）
    ├── also.txt              # 85 条同期进展
    ├── sources.json          # 136 条事件日期、文献题名与来源 URL
    ├── papers.json           # OpenAI 2026.12.12（12 篇）与 12.14（4 篇）数学手稿原题与链接
    └── archive/              # 公开授权历史档案图（Mark I 公有领域；Deep Blue CC BY 2.0）
```

---

## 本地复现与重新渲染

### 环境要求
- Windows 10 / 11，Python 3.11+（制作环境为 Python 3.13）
- 支持 OpenGL 3.3+、CUDA 与 `h264_nvenc` 的 NVIDIA 显卡（制作环境为 RTX 4060 Laptop）
- FFmpeg（需带 `h264_nvenc`、`scale_cuda` 与 `libsoxr`）
- 常用中英文字体（Windows 自带 `times.ttf`、`cambria.ttc`、`bahnschrift.ttf`、`consola.ttf`、`msyh.ttc`；推荐安装 **Noto Serif SC** 与 **Noto Sans SC** 获得最佳衬线质感，缺省时会自动回退到系统字体）

### 安装依赖
```powershell
pip install -r requirements.txt
```

### 一键渲染完整成片
> 本仓库**不包含**配乐音频文件与系统字体，请自备原曲音轨（`《辞九门回忆 + 莫问归期 DJ》0.9×`，`BV1WNsVz9EhB`，约 342.56 秒，112.93 BPM）并通过 `-Music` 参数传入。若更换其他配乐，需同步调整 `src/track.py` 节拍参数与 `src/events.txt` 小节分布。

```powershell
./rebuild.ps1 -Music "你的音乐文件路径.mp4"
```

渲染产物默认输出至 `./output/`：
- `AI发展史_1943-20261219_精修紧凑版_4K60.mp4`（3840×2160 60fps）
- `AI发展史_1943-20261219_精修紧凑版_1080p60.mp4`（1920×1080 60fps）
- `AI发展史_封面_16x9.png`（3840×2160）与 `AI发展史_封面_4x3.png`（2880×2160）
- `时间线与出处.html`（离线交互播放与出处索引页）

### 快速抽帧预览 / 仅导出封面
```powershell
# 仅导出 16:9 与 4:3 双比例封面
python src/make.py --cover --out output/cover.png

# 按时间点快速出 1080p 样张
python src/make.py --width 1920 --check "0,61.8,160.9,205.5,299.5,336.5" --out output/check_
```

---

## 口径说明、致谢与许可

- **口径说明**：本片资料截至 **2026 年 12 月 19 日**；曲线高度及部分机制动图为叙事示意，非能力量化指数。前沿数学与科研突破严格区分研究主张、Lean 形式化核验、同行评议与奖项认定。
- **致谢与上游项目**：本项目致敬并参考了 B 站视频 [《一口气看完AI发展史｜时间开始加速了》（BV1dgnG62E33）](https://www.bilibili.com/video/BV1dgnG62E33) 及其开源仓库 [Nyarlathoteppppp / video-claude](https://github.com/Nyarlathoteppppp/video-claude)（MIT 许可，见 [LICENSE-upstream.txt](LICENSE-upstream.txt)）。本仓库的时间线已更新至 2026 年 12 月 19 日，渲染引擎、着色器、全套动图与混音代码均为重新编写。
- **档案图署名**：
  - `src/archive/Mark_I_Perceptron,_Figure_2_of_operator's_manual.png`：John C. Hay & Albert E. Murray（1960），公有领域（Wikimedia Commons）。
  - `src/archive/Deep_Blue.jpg`：James the photographer / Jim Gardner，[CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)（Wikimedia Commons）。
- **代码许可**：本仓库原创代码采用 [MIT License](LICENSE)。该许可**不包含**第三方配乐的发行授权；公开发布视频前请自行确认配乐授权并保留上述图像与上游署名。
