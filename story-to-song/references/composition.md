# Composition reference

How to encode a song for `synth_engine.py`, plus reusable music-theory building blocks.

## Encoding format

A song is a dict of **sections**; each section is a list of **bars**; each bar is a tuple `(chord_name, notes)` where `notes` is a list of `(note, beats)`.

- **Notes** use scientific pitch: `'C4'`, `'E4'`, `'A3'`, `'G4'`, `'F#4'`. Middle C is `C4`. Use `'R'` for a rest.
- **Beats** are in quarter notes. The engine assumes **4/4**, so each bar's beats should sum to 4 (the engine pads/trims to the bar length if not).
- **Chord names** must exist in `CHORDS`/`ROOT` in the engine. Supplied: `C, Am, Em, F, G, Dm, G/B`. Add triads as needed (e.g. `'D':['D3','F#3','A3']`).

A chords-only section (intro/outro) is just bars whose only note is a rest: `('C',[('R',4)])`.

## Translating 简谱 (numbered notation) to note names

With `1=C` (C major), middle octave:

| 简谱 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|------|---|---|---|---|---|---|---|
| note | C4 | D4 | E4 | F4 | G4 | A4 | B4 |

- A dot **below** a number → one octave down (`5.` → `G3`, `6.` → `A3`, `7.` → `B3`).
- A dot **above** → one octave up (`1'` → `C5`).
- A dash `—` extends the previous note's duration (add its beats to that note).

So 简谱 `0 3 3 2 | 1 — 7. 0` becomes:
`[('R',1),('E4',1),('E4',1),('D4',1)]` then `[('C4',2),('B3',1),('R',1)]`.

## Reliable chord progressions by mood

- **Wistful ballad (verse):** `C — G/B — Am — Em — F — C — Dm — G`
- **Tearjerker chorus (4-5-3-6):** `F — G — Em — Am — F — G — C — C`
- **Building bridge (loop):** `Am — Em — F — G`
- **Bright/hopeful:** `C — G — Am — F` (the "four-chord" pop loop)
- **Melancholy minor:** `Am — F — C — G` or `Am — G — F — E`

## Melody-writing tips

- **Verses** stay lower and narrow in range (restraint, tension). **Chorus** lifts higher — reach up to `6`/high A for the emotional release.
- Move mostly by **steps** (adjacent notes); save **leaps** for emphasis.
- **Resolve** phrase endings to a chord tone (the root or third of the current chord) so they feel settled.
- Repeat a rhythmic/melodic motif across lines so the song is memorable.
- Keep the male vocal comfort zone roughly **G3–D4** for verses; the synth lead can sit there or an octave context that reads clearly.

## Complete worked example

```python
from synth_engine import export_song

BPM = 70

verse = [
 ('C',   [('R',1),('E4',1),('E4',1),('D4',1)]),
 ('G/B', [('C4',2),('B3',1),('R',1)]),
 ('Am',  [('A3',1),('C4',1),('E4',1),('E4',1)]),
 ('Em',  [('D4',2),('B3',2)]),
 ('F',   [('F4',1),('E4',1),('D4',1),('C4',1)]),
 ('C',   [('E4',1),('E4',1),('G4',2)]),
 ('Dm',  [('F4',1),('E4',1),('D4',2)]),
 ('G',   [('D4',1),('C4',1),('B3',2)]),
]
chorus = [
 ('F',  [('G4',1),('G4',1),('A4',1),('G4',1)]),
 ('G',  [('E4',1),('E4',1),('D4',2)]),
 ('Em', [('C4',1),('D4',1),('E4',1),('E4',1)]),
 ('Am', [('D4',2),('C4',2)]),
 ('F',  [('A4',1),('A4',1),('G4',1),('E4',1)]),
 ('G',  [('G4',1),('D4',1),('E4',2)]),
 ('C',  [('C4',1),('D4',1),('E4',1),('G4',1)]),
 ('C',  [('D4',1),('C4',2),('R',1)]),
]
intro = [('C',[('R',4)]),('Am',[('R',4)]),('F',[('R',4)]),('G',[('R',4)])]
outro = [('C',[('R',4)]),('C',[('R',4)])]

info = export_song(
    sections={'intro':intro,'verse':verse,'chorus':chorus,'outro':outro},
    arrangement=['intro','verse','chorus','verse','chorus','outro'],
    bpm=BPM,
    out_path='/mnt/user-data/outputs/song_demo.mp3',
)
print(info)  # {'duration_s': ..., 'path': ...}
```

Then present `/mnt/user-data/outputs/song_demo.mp3` with `present_files`.

## Tuning the sound

- Slower BPM (60–72) = more ballad/emotional; faster (90–120) = lighter, with motion.
- For a sparser "guitar-folk" feel, lower the pad amplitude in `pad()` or drop the 3rd harmonic.
- `backing_gain` in `export_song` balances chords/bass against the lead melody.
