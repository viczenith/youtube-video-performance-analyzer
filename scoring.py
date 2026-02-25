"""
Bonus engagement scoring system.

Gives each video a 0-100 score based on the 5 signals extracted.
Not ML, just a weighted rule-based model. Higher = better predicted engagement.
"""

import os
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")


def load_results() -> list[dict]:
    results_path = os.path.join(OUTPUT_DIR, "full_results.json")
    with open(results_path, "r") as f:
        return json.load(f)


def score_scene_changes(changes_per_min: float) -> float:
    """~20/min is great, ~10 is meh, <5 is bad."""
    if changes_per_min >= 20:
        return 100
    elif changes_per_min >= 15:
        return 80 + (changes_per_min - 15) * 4
    elif changes_per_min >= 10:
        return 50 + (changes_per_min - 10) * 6
    elif changes_per_min >= 5:
        return 20 + (changes_per_min - 5) * 6
    else:
        return max(0, changes_per_min * 4)


def score_motion(avg_motion: float) -> float:
    """~17 is great, ~12 is okay, <8 is sluggish."""
    if avg_motion >= 18:
        return 100
    elif avg_motion >= 14:
        return 70 + (avg_motion - 14) * 7.5
    elif avg_motion >= 10:
        return 40 + (avg_motion - 10) * 7.5
    elif avg_motion >= 5:
        return 10 + (avg_motion - 5) * 6
    else:
        return max(0, avg_motion * 2)


def score_loudness_variance(loudness_std: float) -> float:
    """Sweet spot is 5-10 dB. Too flat = boring, too wild = chaotic."""
    if 5 <= loudness_std <= 10:
        return 100
    elif 3 <= loudness_std < 5:
        return 60 + (loudness_std - 3) * 20
    elif 10 < loudness_std <= 15:
        return 60 + (15 - loudness_std) * 8
    elif loudness_std < 3:
        return max(0, loudness_std * 20)
    else:
        return max(0, 100 - (loudness_std - 10) * 5)


def score_silence(silence_pct: float) -> float:
    """Less silence = better. Under 2% is great, over 20% is rough."""
    if silence_pct <= 1:
        return 100
    elif silence_pct <= 5:
        return 80 + (5 - silence_pct) * 5
    elif silence_pct <= 15:
        return 40 + (15 - silence_pct) * 4
    elif silence_pct <= 30:
        return 10 + (30 - silence_pct) * 2
    else:
        return max(0, 10 - (silence_pct - 30) * 0.3)


def score_brightness_variance(brightness_std: float) -> float:
    """20-40 range is normal for edited content. Extremes either way are suspect."""
    if 20 <= brightness_std <= 40:
        return 100
    elif 15 <= brightness_std < 20:
        return 70 + (brightness_std - 15) * 6
    elif 40 < brightness_std <= 50:
        return 70 + (50 - brightness_std) * 3
    elif brightness_std < 15:
        return max(0, brightness_std * 4.7)
    else:
        return max(0, 100 - (brightness_std - 40) * 3)


def calculate_engagement_score(result: dict) -> dict:
    """Weighted score across all 5 signals. Scene pacing matters most (30%),
    dead air second (25%), then motion, loudness, brightness."""
    scene_score = score_scene_changes(result["scene"]["scene_changes_per_minute"])
    motion_score = score_motion(result["motion"]["avg_motion"])
    loudness_score = score_loudness_variance(result["audio"]["loudness_std_db"])
    silence_score = score_silence(result["audio"]["silence_percentage"])
    brightness_score = score_brightness_variance(result["brightness"]["brightness_std"])

    # Weighted average
    weights = {
        "Scene Pacing": 0.30,
        "Motion Energy": 0.20,
        "Audio Dynamics": 0.15,
        "No Dead Air": 0.25,
        "Visual Variety": 0.10,
    }

    component_scores = {
        "Scene Pacing": round(scene_score, 1),
        "Motion Energy": round(motion_score, 1),
        "Audio Dynamics": round(loudness_score, 1),
        "No Dead Air": round(silence_score, 1),
        "Visual Variety": round(brightness_score, 1),
    }

    overall = sum(component_scores[k] * weights[k] for k in weights)

    return {
        "video_key": result["video_key"],
        "title": result["title"],
        "channel": result["channel"],
        "classification": result["classification"],
        "views": result["views"],
        "overall_score": round(overall, 1),
        "component_scores": component_scores,
        "weights": weights,
        "grade": get_grade(overall),
    }


def get_grade(score: float) -> str:
    if score >= 90: return "A+"
    elif score >= 80: return "A"
    elif score >= 70: return "B+"
    elif score >= 60: return "B"
    elif score >= 50: return "C"
    elif score >= 40: return "D"
    else: return "F"


def create_score_visualization(scored_results: list[dict]):
    fig, axes = plt.subplots(1, 2, figsize=(16, 7))
    fig.suptitle("Video Engagement Potential Score (Bonus)",
                 fontsize=15, fontweight="bold")

    # overall scores
    ax = axes[0]
    labels = [f"{r['video_key']}\n({r['channel']})" for r in scored_results]
    scores = [r["overall_score"] for r in scored_results]
    colors = ["#2ecc71" if r["classification"] == "HIGH" else "#e74c3c" for r in scored_results]

    bars = ax.barh(labels, scores, color=colors, edgecolor="white", linewidth=2, height=0.6)
    ax.set_xlim(0, 105)
    ax.set_xlabel("Engagement Potential Score (0-100)", fontsize=12)
    ax.set_title("Overall Engagement Score", fontweight="bold", fontsize=13)

    for bar, score, result in zip(bars, scores, scored_results):
        ax.text(score + 1.5, bar.get_y() + bar.get_height() / 2,
                f"{score:.0f}/100 ({result['grade']})",
                va="center", fontsize=12, fontweight="bold")

    ax.axvline(x=70, color="gray", linestyle="--", alpha=0.5, label="'Good' threshold")
    ax.legend(loc="lower right")

    # component breakdown per video
    ax2 = axes[1]
    components = list(scored_results[0]["component_scores"].keys())
    x = np.arange(len(components))
    width = 0.18

    for i, r in enumerate(scored_results):
        vals = [r["component_scores"][c] for c in components]
        color = "#2ecc71" if r["classification"] == "HIGH" else "#e74c3c"
        alpha = 0.9 if r["classification"] == "HIGH" else 0.7
        ax2.bar(x + i * width, vals, width, label=r["video_key"],
                color=color, alpha=alpha, edgecolor="white")

    ax2.set_xlabel("Signal Component", fontsize=11)
    ax2.set_ylabel("Component Score (0-100)", fontsize=11)
    ax2.set_title("Score Breakdown by Signal", fontweight="bold", fontsize=13)
    ax2.set_xticks(x + width * 1.5)
    ax2.set_xticklabels(components, rotation=25, ha="right", fontsize=10)
    ax2.legend(fontsize=9)
    ax2.set_ylim(0, 110)

    plt.tight_layout()
    score_path = os.path.join(OUTPUT_DIR, "engagement_scores.png")
    fig.savefig(score_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved {score_path}")


def main():
    print("Engagement Scoring System (Bonus)")
    print("-" * 35)

    results = load_results()
    scored = []

    for r in results:
        score_result = calculate_engagement_score(r)
        scored.append(score_result)

        print(f"\n  {r['video_key']} — {r['title'][:45]}")
        print(f"  Class: {r['classification']} | Views: {r['views']:,}")
        print(f"  Overall Score: {score_result['overall_score']}/100 ({score_result['grade']})")
        print(f"  Components:")
        for comp, val in score_result["component_scores"].items():
            weight = score_result["weights"][comp]
            print(f"    {comp:20s}: {val:5.1f}/100 (weight: {weight:.0%})")

    print("\nBuilding score chart...")
    create_score_visualization(scored)

    scores_path = os.path.join(OUTPUT_DIR, "engagement_scores.json")
    with open(scores_path, "w") as f:
        json.dump(scored, f, indent=2)

    print("\nResults:")
    for s in scored:
        emoji = "HIGH" if s["classification"] == "HIGH" else " LOW"
        print(f"  [{emoji}] {s['video_key']:8s} → {s['overall_score']:5.1f}/100 ({s['grade']:2s}) | {s['views']:>12,} views | {s['channel']}")
    
    high_avg = np.mean([s["overall_score"] for s in scored if s["classification"] == "HIGH"])
    low_avg = np.mean([s["overall_score"] for s in scored if s["classification"] == "LOW"])
    print(f"\n  HIGH avg: {high_avg:.1f}/100")
    print(f"  LOW avg:  {low_avg:.1f}/100")
    print(f"  Gap:      {high_avg - low_avg:+.1f} points")


if __name__ == "__main__":
    main()
