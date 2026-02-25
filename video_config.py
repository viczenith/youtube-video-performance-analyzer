"""
The 4 videos I picked for this project.
All Minecraft so the comparison is apples-to-apples.
"""

VIDEOS = {
    "high_1": {
        "url": "https://www.youtube.com/watch?v=tylNqtyj0gs",
        "title": "Minecraft Speedrunner VS 3 Hunters GRAND FINALE",
        "channel": "Dream",
        "subscribers": "34M",
        "views": 140_477_701,
        "likes": 4_979_041,
        "comments_est": 200_000,
        "duration_min": 39,
        "upload_date": "2020-08-07",
        "like_to_view_ratio": 3.54,
        "classification": "HIGH",
        "classification_reason": (
            "140M+ views and ~5M likes. Dream's Manhunt series is basically a cultural"
            " phenomenon in the Minecraft space. 3.54% like-to-view ratio is insane."
        ),
    },
    "high_2": {
        "url": "https://www.youtube.com/watch?v=KVNfYikQu48",
        "title": "Minecraft, But Crafts Are Random...",
        "channel": "PrestonPlayz",
        "subscribers": "17M",
        "views": 6_659_811,
        "likes": 101_018,
        "comments_est": 10_000,
        "duration_min": 20,
        "upload_date": "2024-01-01",
        "like_to_view_ratio": 1.52,
        "classification": "HIGH",
        "classification_reason": (
            "6.6M views, 101K likes. PrestonPlayz is a massive gaming creator"
            " (17M subs, 8B+ lifetime views). Solid numbers even by his standards."
        ),
    },
    "low_1": {
        "url": "https://www.youtube.com/watch?v=rnEJTtHI2QU",
        "title": "Yet another Minecraft Skybedrock restart",
        "channel": "Mairondil",
        "subscribers": "11",
        "views": 9,
        "likes": 0,
        "comments_est": 0,
        "duration_min": 120,
        "upload_date": "2025-09-01",
        "like_to_view_ratio": 0.0,
        "classification": "LOW",
        "classification_reason": (
            "9 views, 0 likes, 11 subscribers. Basically only the creator"
            " and maybe a friend watched this. Zero engagement."
        ),
    },
    "low_2": {
        "url": "https://www.youtube.com/watch?v=hRaekVza0Q4",
        "title": "Minecraft: better minecraft skyblock ep.1",
        "channel": "sophienix Neuroi",
        "subscribers": "457",
        "views": 33,
        "likes": 0,
        "comments_est": 0,
        "duration_min": 90,
        "upload_date": "2025-06-01",
        "like_to_view_ratio": 0.0,
        "classification": "LOW",
        "classification_reason": (
            "33 views and 0 likes, even with ~457 subs. Nobody is engaging"
            " with the video at all. Classic example of low-performing content."
        ),
    },
}

# only analyze the first 10 minutes of each video
ANALYSIS_DURATION_SECONDS = 600
