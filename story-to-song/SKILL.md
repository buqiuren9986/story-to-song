---
name: story-to-song
description: Turn a personal story, experience, or emotional situation into an original song — write the lyrics, compose the music (key, tempo, chords, melody in numbered notation), and render a listenable instrumental demo as an audio file. Use this whenever the user provides a story, memory, relationship, or feeling and wants it made into a song, lyrics, or a melody — including phrases like "为我写首歌", "把这个故事写成歌", "谱曲", "create a song from this", "write lyrics about", or when they hand over background material and ask for a song. Trigger even if the user only says "写成歌曲" without specifying lyrics vs. music, and default to producing both lyrics and an instrumental demo unless they ask for only one. Works for Chinese or English songs.
---

# Story to Song

Turn a story or feeling into a finished song: **distilled lyrics + a composed melody + a playable instrumental demo**.

The work happens in three stages. Do them in order, and pause for the user's reaction after each — songwriting is iterative and the user's taste steers everything.

1. **Lyrics** — distill the story into imagery and emotion
2. **Composition** — key, tempo, chord progression, melody (numbered notation)
3. **Instrumental demo** — render an audio file the user can actually hear

A natural fourth stage (adding a synthesized vocal that sings the lyrics on the melody) is possible but is **not** part of this skill — offer it as a next step only if the user asks.

---

## Stage 1 — Write the lyrics

### The one rule that matters most: distill, don't retell

The story the user gives you is **background, not content**. The single most common mistake is turning the lyrics into a chronological play-by-play of what happened ("we met in high school, then she failed the exam, then I..."). That produces a flat report, not a song.

Instead, **extract the story's images, objects, and turning-point feelings, then build lyrics around those**. A whole chapter of the story should collapse into one concrete image.

**Example of the transformation:**
- Story detail: "I sat in class obsessing over the girl one floor below, fantasizing about bumping into her in the stairwell."
- ❌ Retelling: "你坐在我楼下，我每天都想着你，想在楼梯遇见你"
- ✅ Distilled: "只是一层楼的距离　我却走完整个青春" (one floor away, yet I walked my whole youth to cross it)

Keep the most **concrete, specific objects** from the story (a stairwell, a train station, a friend request, getting drunk) — specificity is what makes a song feel true — but render them as **images and feelings**, not as a timeline of events. The emotion is the destination; the story only lives in the background.

### Practical lyric guidance

- **Find the emotional core first.** What is the one feeling the whole story leaves behind? (longing, regret, warmth, the ache of "almost"). Write toward that.
- **Pick a title that is an image, not a summary.** ("楼下" / "Downstairs", not "我和她的爱情故事").
- **Structure:** 主歌 (verse) → 副歌 (chorus) → 主歌 → 副歌 → 桥段 (bridge) → 尾声 (outro). The chorus is the emotional release and should be the most singable, repeatable line. The bridge shifts perspective or lifts the emotion.
- **Rhyme and rhythm** loosely — natural phrasing beats forced rhyme. Keep lines roughly even in syllable count within a section so they're singable.
- **Let lines breathe.** Short lines, repetition, and a single recurring image (a "hook") are more powerful than packing in detail.

Label each section clearly (`[主歌1]`, `[副歌]`, `[桥段]`, `[尾声]`). After presenting, ask which direction to push: more folk/narrative, more lyrical-pop with a big chorus, or more colloquial — and which lines don't land.

---

## Stage 2 — Compose the music

Only start once the lyrics feel close. Present the composition as a clear spec the user (or a musician) could actually play:

- **Key:** Choose to match the mood. For wistful/melancholy songs, C major with heavy borrowing from Am/Em works well; minor keys for darker feels. Match the singer's range (male voices sit comfortably around G3–D4 for verses).
- **Tempo & meter:** e.g. 70 BPM, 4/4 for a ballad. Faster for upbeat.
- **Chord progression** per section. Reliable emotional progressions:
  - Verse: `C — G/B — Am — Em — F — C — Dm — G`
  - Chorus (the "tearjerker" 4-5-3-6): `F — G — Em — Am — F — G — C — C`
  - Bridge (loop to build): `Am — Em — F — G`
- **Melody in numbered notation (简谱)**, where `1=C`. Use `.` below for low octave, `'` above for high. Verses sit lower and more restrained; the **chorus lifts higher** (up to `6`/high A) for release. Give the melody for at least the verse and chorus.

Present this so the user can hear it in their head, then tell them they're about to get an actual audio demo.

---

## Stage 3 — Render the instrumental demo

Produce an audio file so the user can hear the melody, not just read it. The environment has no soundfont synth, so synthesize the waveform directly with numpy/scipy and export via ffmpeg.

**Use the bundled engine** at `scripts/synth_engine.py` — it provides note→frequency conversion, three voices (lead/pad/bass), per-section rendering, reverb, and MP3 export. Read `references/composition.md` for the full music-encoding format and a complete worked example before writing the song definition.

Workflow:
1. `pip install midiutil --break-system-packages -q` is **not** needed — the engine is pure numpy/scipy. Just confirm `numpy`, `scipy`, and `ffmpeg` are present.
2. Copy `scripts/synth_engine.py` to your working dir, then write a short song-definition script that imports it, defines each section as `(chord, [(note, beats), ...])` bars matching your Stage-2 melody, sets the arrangement order (e.g. intro → verse → chorus → bridge → chorus → outro), and calls `export_song(...)`.
3. Save the MP3 to `/mnt/user-data/outputs/` and present it with `present_files`.

Keep the lead melody synth as the carrier of the tune, chords as a soft pad, and a simple bass on the root. A 2-minute demo covering the main sections is plenty.

After presenting, offer concrete next moves: adjust melody/tempo/key, change the arrangement, push toward pure guitar-folk, or — if they ask — add a synthesized vocal that sings the lyrics on top (a separate, more involved step).

---

## Quick reference

| Stage | Output | Key principle |
|-------|--------|---------------|
| 1. Lyrics | Labeled sections (verse/chorus/bridge/outro) | **Distill imagery & emotion — never retell the plot** |
| 2. Composition | Key, tempo, chords, 简谱 melody | Match mood; chorus lifts higher than verse |
| 3. Demo | MP3 in outputs/ | numpy/scipy synth → ffmpeg; melody + chords + bass |

Pause for feedback after each stage. The user's reaction is the real spec.
