# story-to-song · 故事改编成歌

[English](#english) | [中文](#中文)

A [Claude Skill](https://support.claude.com/en/articles/12512180-use-skills-in-claude) that turns a personal story, memory, or feeling into an original song — distilled lyrics, a composed melody (key / tempo / chords / numbered notation), and a playable instrumental demo rendered to audio.

把一段个人故事、回忆或情绪做成一首原创歌曲的 Claude Skill —— 提炼式歌词、谱好的旋律（调性 / 速度 / 和弦 / 简谱），以及一段可直接播放的器乐 demo 音频。

---

## English

### What it does

Given a story as **background** (not as content), this skill guides Claude through three stages:

1. **Lyrics** — distill the story into imagery and emotion instead of retelling the plot. A whole chapter collapses into a single concrete image.
2. **Composition** — choose key, tempo, chord progression, and write the melody in numbered notation (简谱). Verses stay restrained; the chorus lifts for release.
3. **Instrumental demo** — synthesize the melody, chords, and bass directly with numpy/scipy (no soundfont needed) and export an MP3 you can actually listen to.

The core principle: **distill, don't retell.** The emotion is the destination; the story only lives in the background.

### Repository layout

```
story-to-song/            # English version of the skill
├── SKILL.md
├── references/
│   └── composition.md     # notation format, chord progressions, worked example
└── scripts/
    └── synth_engine.py    # pure numpy/scipy audio engine + ffmpeg export

story-to-song-zh/         # Chinese version (identical structure, Chinese docs)
├── SKILL.md
├── references/composition.md
└── scripts/synth_engine.py
```

### Requirements

- Python with `numpy` and `scipy`
- `ffmpeg` on the system path (for MP3 export)

### Installing as a Claude Skill

Zip the skill folder you want (`story-to-song/` or `story-to-song-zh/`), then in the Claude desktop or web app go to **Customize → Skills**, click **Upload a skill**, and select the zip. Make sure **Code execution** is enabled under **Settings → Capabilities**. See the [official guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Using the audio engine standalone

```python
from synth_engine import export_song

verse = [
    ('C',   [('R',1),('E4',1),('E4',1),('D4',1)]),
    ('Am',  [('A3',1),('C4',1),('E4',1),('E4',1)]),
]
chorus = [
    ('F',  [('G4',1),('G4',1),('A4',1),('G4',1)]),
    ('C',  [('C4',1),('D4',1),('E4',1),('G4',1)]),
]

export_song(
    sections={'verse': verse, 'chorus': chorus},
    arrangement=['verse', 'chorus'],
    bpm=70,
    out_path='song_demo.mp3',
)
```

See `story-to-song/references/composition.md` for the full encoding format.

### License

MIT — see [LICENSE](LICENSE).

---

## 中文

### 这个 skill 做什么

把一段故事当作**背景**（而不是内容），引导 Claude 走三个阶段：

1. **歌词** —— 把故事提炼成意象和情绪，而不是复述情节。整整一段故事浓缩成一个具体的画面。
2. **谱曲** —— 选定调性、速度、和弦进行，用简谱写出旋律。主歌克制，副歌抬高以释放情绪。
3. **器乐 demo** —— 用 numpy/scipy 直接合成旋律、和弦与贝斯（无需音源），导出一段能真正听的 MP3。

核心原则：**提炼，不要复述。** 情绪是落点，故事只活在背景里。

### 仓库结构

```
story-to-song/            # 英文版 skill
├── SKILL.md
├── references/
│   └── composition.md     # 编码格式、和弦进行、完整范例
└── scripts/
    └── synth_engine.py    # 纯 numpy/scipy 音频引擎 + ffmpeg 导出

story-to-song-zh/         # 中文版（结构相同，文档为中文）
├── SKILL.md
├── references/composition.md
└── scripts/synth_engine.py
```

### 运行环境

- 装有 `numpy` 和 `scipy` 的 Python
- 系统路径里有 `ffmpeg`（用于导出 MP3）

### 作为 Claude Skill 安装

把你想用的那个 skill 文件夹（`story-to-song/` 或 `story-to-song-zh/`）压缩成 zip，然后在 Claude 桌面端或网页端进入 **Customize → Skills（自定义 → 技能）**，点 **Upload a skill（上传技能）**，选择该 zip。注意先在 **Settings → Capabilities（设置 → 功能）** 里开启 **Code execution（代码执行）**。详见[官方指南](https://support.claude.com/en/articles/12512180-use-skills-in-claude)。

### 单独使用音频引擎

```python
from synth_engine import export_song

verse = [
    ('C',   [('R',1),('E4',1),('E4',1),('D4',1)]),
    ('Am',  [('A3',1),('C4',1),('E4',1),('E4',1)]),
]
chorus = [
    ('F',  [('G4',1),('G4',1),('A4',1),('G4',1)]),
    ('C',  [('C4',1),('D4',1),('E4',1),('G4',1)]),
]

export_song(
    sections={'verse': verse, 'chorus': chorus},
    arrangement=['verse', 'chorus'],
    bpm=70,
    out_path='song_demo.mp3',
)
```

完整的编码格式见 `story-to-song-zh/references/composition.md`。

### 许可证

MIT —— 见 [LICENSE](LICENSE)。
