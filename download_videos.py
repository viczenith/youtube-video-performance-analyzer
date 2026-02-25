"""
grabs the YouTube videos needed for the analysis.
Uses yt-dlp in combined format so don't need ffmpeg at this step.
"""

import os
import yt_dlp
from video_config import VIDEOS


DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(DATA_DIR, exist_ok=True)


def download_video(video_key: str, video_info: dict) -> str:
    """Download one video. Skips if the file already exists."""
    output_path = os.path.join(DATA_DIR, f"{video_key}.mp4")

    if os.path.exists(output_path):
        size_mb = os.path.getsize(output_path) / (1024 * 1024)
        print(f"  Already have {video_key} ({size_mb:.1f} MB), skipping.")
        return output_path

    url = video_info["url"]
    title = video_info["title"]
    print(f"  Downloading {video_key}: {title}")
    print(f"    {url}")

    # combined format = video+audio already muxed, no ffmpeg merge needed
    ydl_opts = {
        "format": "best[height<=720][ext=mp4]/best[ext=mp4]/best",
        "outtmpl": output_path,
        "noplaylist": True,
        "quiet": False,
        "no_warnings": False,
        "socket_timeout": 60,
        "retries": 3,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        if os.path.exists(output_path):
            size_mb = os.path.getsize(output_path) / (1024 * 1024)
            print(f"  Done — {output_path} ({size_mb:.1f} MB)")
            return output_path
        else:
            print(f"  File not found after download: {output_path}")
            return None
    except Exception as e:
        print(f"  Failed to download {video_key}: {e}")
        return None


def main():
    print("Downloading videos for analysis")
    print(f"{len(VIDEOS)} videos -> {DATA_DIR}")
    print(f"(We'll trim to 10 min during analysis.)\n")

    results = {}
    for key, info in VIDEOS.items():
        results[key] = download_video(key, info)
        print()

    print("\nSummary:")
    for key, path in results.items():
        status = "OK" if path and os.path.exists(path) else "FAILED"
        size = ""
        if path and os.path.exists(path):
            size = f" ({os.path.getsize(path) / (1024*1024):.1f} MB)"
        print(f"  {key}: [{status}] {path or 'N/A'}{size}")

    failed = [k for k, v in results.items() if not v or not os.path.exists(v)]
    if failed:
        print(f"\n{len(failed)} video(s) failed: {failed}")
    else:
        print("\nAll good.")


if __name__ == "__main__":
    main()
