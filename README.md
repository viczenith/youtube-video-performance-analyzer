# YouTube Video Performance Analyzer

**Python (ML / Data) Developer – Technical Test**  
**Tactology Global**  
**Author:** Victor Godwin | **Date:** February 2026

---

## What This Project Does

I built a Python pipeline that analyzes YouTube gaming videos to find measurable differences between videos that do well and videos that don't. The idea is simple: download some Minecraft videos, extract signals from their video and audio tracks, compare the numbers, and see what patterns jump out.

I picked 4 Minecraft videos - 2 with millions of views and strong engagement, and 2 with almost no views at all. Then I ran each one through 5 signal extraction functions (scene detection, motion analysis, audio loudness, silence detection, and brightness tracking) and compared the results.

The whole thing runs from the command line. No web interface needed, though I did include a bonus scoring system that grades videos on a 0-100 scale.

---

## How to Run

### Prerequisites

- Python 3.10+ (tested on Python 3.13)
- Internet connection (for downloading videos the first time)

### Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Download the 4 YouTube videos (~930 MB total)
python download_videos.py

# 3. Run the full analysis pipeline
python analyze.py

# 4. (The Optional) Run the bonus engagement scoring system
python scoring.py
```

### Output

All results are saved to the `output/` folder:

| File | Description |
|------|-------------|
| `insights.md` | 1-page actionable insight summary |
| `signal_comparison.png` | Bar chart comparing all 5 signals across 4 videos |
| `high_vs_low_averages.png` | HIGH vs LOW average comparison chart |
| `comparison_data.csv` | Raw signal data in CSV format |
| `full_results.json` | Complete extraction results as JSON |
| `engagement_scores.png` | (Bonus) Engagement score breakdown |

---

## Video Selection

All videos are from the **Minecraft gaming** niche.

### High-Performing

| Video | Channel | Views | Likes | Like/View % |
|-------|---------|-------|-------|-------------|
| Minecraft Speedrunner VS 3 Hunters GRAND FINALE | Dream (34M subs) | 140.5M | 4.98M | 3.54% |
| Minecraft, But Crafts Are Random... | PrestonPlayz (17M subs) | 6.66M | 101K | 1.52% |

### Low-Performing

| Video | Channel | Views | Likes | Like/View % |
|-------|---------|-------|-------|-------------|
| Yet another Minecraft Skybedrock restart | Mairondil (11 subs) | 9 | 0 | 0% |
| Minecraft: better minecraft skyblock ep.1 | sophienix Neuroi (457 subs) | 33 | 0 | 0% |

**Why I picked these videos:** I classified them based on engagement — views, likes, and like-to-view ratio. The high-performing ones come from major Minecraft creators (Dream, PrestonPlayz) with established audiences and strong engagement. The low-performing ones are from tiny channels where the videos barely got seen. The contrast is intentionally extreme so the signal differences would be clear and easy to interpret.

---

## Why I Chose These Signals

| # | Signal | Why I Picked It |
|---|--------|----------------|
| 1 | **Scene Change Frequency** | When a video cuts to a new shot or overlay, viewers stay engaged. I wanted to measure how often that happens. |
| 2 | **Motion Intensity** | Lots of movement on screen usually means action or editing energy. Static screens feel boring. |
| 3 | **Audio Loudness Variance** | Good creators vary their voice and audio — louder for hype, softer for storytelling. Flat audio is a red flag. |
| 4 | **Silence / Dead-Air Ratio** | Nothing kills engagement faster than silence. If 20% of your video is quiet, that's 2 minutes of dead air in a 10-min video. |
| 5 | **Visual Brightness Variance** | A quick way to detect editing variety — overlays, transitions, and effects all shift the screen brightness. |

---

## Assumptions I Made

1. **Only analyzed the first 10 minutes.** This is the critical retention window — if someone sticks around past the first 10 minutes, they'll probably watch the rest. So this is the most important part to get right.
2. **All videos are Minecraft.** Keeping everything in the same niche makes the comparison fair. You can't compare a cooking video to a gaming video and draw useful conclusions. That was the instruction given although.
3. **Views and likes = performance.** Not a perfect proxy (algorithm plays a huge role), but it's the best public data available.
4. **720p resolution.** I capped downloads at 720p. It's high enough for accurate frame analysis but keeps file sizes reasonable.
5. **Frame sampling.** I don't analyze every single frame — I sample every 5th to 15th frame depending on the signal. This keeps processing fast (~2 min per video instead of ~15 min) without losing meaningful accuracy.

---

## What This Won't Tell You

- **It's only 4 videos.** Enough to spot obvious patterns, not enough for real statistical claims. In production, you'd want hundreds.
- **Views aren't just about content quality.** The algorithm, thumbnails, titles, and creator's existing audience all play a massive role. I can say the *content itself* is measurably different — I can't say that's the only reason one did better.
- **Only Minecraft.** A tutorial channel or a vlog channel would likely show very different signal patterns.
- **No retention data.** YouTube Analytics would show exactly where people dropped off. I don't have access to that, so I'm using the signals I can extract.
- **Audio quality varies.** The low-quality downloads sometimes have compressed audio, which could skew loudness measurements slightly.

---

## Design Decisions

| What I Did | Why |
|-----------|-----|
| Used OpenCV histogram comparison for scene detection | It's simple, fast, and catches real visual changes reliably. Didn't need a deep learning model for this. |
| Sampled every 5-15 frames instead of every frame | Speeds up processing from ~15 min to ~2 min per video. The signal quality doesn't change meaningfully. |
| Used brightness variance as the 5th signal | It's a nice composite measure — any time something visual changes (overlay, transition, facecam), brightness shifts. One metric captures a lot. |
| Downloaded combined video format (no separate audio+video) | Avoids needing system-level ffmpeg for the download step. I extract audio separately during analysis using a bundled ffmpeg. |

---

## Project Structure

```
VictorGodwin_Python_ML_Data_Developer/
├── analyze.py              # Main analysis pipeline (signals + comparison + visualization)
├── download_videos.py      # Downloads YouTube videos via yt-dlp
├── video_config.py         # Video URLs, metadata, and classification
├── scoring.py              # (Bonus) Engagement scoring system
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── .gitignore
└── output/                 # Analysis results (pre-generated)
    ├── insights.md         # Actionable insight summary
    ├── signal_comparison.png
    ├── high_vs_low_averages.png
    ├── comparison_data.csv
    ├── full_results.json
    ├── engagement_scores.png
    └── engagement_scores.json
```

> **Note:** The `data/` folder (containing the 4 downloaded .mp4 files) is not included due to size (~930 MB). Run `python download_videos.py` to fetch them.

---

## Libraries Used

| Library | Purpose |
|---------|---------|
| `opencv-python` | Video frame analysis (scene detection, motion, brightness) |
| `librosa` | Audio feature extraction (loudness, silence detection) |
| `yt-dlp` | YouTube video downloading |
| `imageio[ffmpeg]` | Bundles the ffmpeg binary used for extracting audio from mp4 |
| `matplotlib` / `seaborn` | Data visualization and chart styling |
| `pandas` / `numpy` | Data manipulation and statistics |
| `scipy` | Numerical routines used internally by librosa |
| `soundfile` | Audio file I/O, used by librosa for loading WAV files |
